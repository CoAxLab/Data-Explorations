# Explicit white plot background keeps exported graphics legible in light/dark viewers.
options(repr.plot.width=7, repr.plot.height=5, repr.plot.res=120, repr.plot.bg="white")
par(bg="white")

# Shared, inspectable tools for the Data Explorations teaching simulations.
# These are teaching data, not estimates from participants or published datasets.
simulate_trials <- function(seed = 432, n_subjects = 36, n_items = 30) {
  set.seed(seed)
  subjects <- data.frame(subject = factor(seq_len(n_subjects)),
                         baseline = rnorm(n_subjects, 0, 65))
  items <- data.frame(item = factor(seq_len(n_items)),
                     length = sample(3:12, n_items, replace = TRUE),
                     frequency = runif(n_items, 1, 7),
                     item_effect = rnorm(n_items, 0, 25))
  d <- expand.grid(subject = subjects$subject, item = items$item)
  d <- merge(merge(d, subjects, by = "subject"), items, by = "item")
  d$trial_id <- seq_len(nrow(d))
  d$rt <- 650 + 12 * d$length - 28 * d$frequency + d$baseline +
    d$item_effect + rnorm(nrow(d), 0, 45)
  d$correct <- rbinom(nrow(d), 1, plogis(2 - .16 * d$length + .35 * d$frequency))
  d[c("trial_id", "subject", "item", "length", "frequency", "rt", "correct")]
}

split_groups <- function(group, proportion = .8, seed = 432) {
  stopifnot(length(group) > 1, !anyNA(group), proportion > 0, proportion < 1)
  set.seed(seed)
  ids <- unique(as.character(group))
  stopifnot(length(ids) >= 2)
  n <- max(1, min(length(ids) - 1, floor(proportion * length(ids))))
  chosen <- ids[sample.int(length(ids), n)]
  train <- which(as.character(group) %in% chosen)
  test <- setdiff(seq_along(group), train)
  stopifnot(length(intersect(train, test)) == 0,
            length(intersect(group[train], group[test])) == 0)
  list(train = train, test = test)
}

group_folds <- function(group, k = 5, seed = 432) {
  ids <- unique(as.character(group))
  stopifnot(!anyNA(group), k >= 2, k <= length(ids))
  set.seed(seed)
  assignment <- sample(rep(seq_len(k), length.out = length(ids)))
  assignment[match(as.character(group), ids)]
}

mse <- function(actual, predicted) {
  stopifnot(length(actual) == length(predicted), all(is.finite(actual)),
            all(is.finite(predicted)))
  mean((actual - predicted)^2)
}

binary_metrics <- function(y, probability, threshold = .5) {
  stopifnot(length(y) == length(probability), all(y %in% c(0, 1)),
            all(is.finite(probability)), all(probability >= 0 & probability <= 1))
  predicted <- as.integer(probability >= threshold)
  p <- pmin(pmax(probability, 1e-12), 1 - 1e-12)
  safe_ratio <- function(a, b) if (b == 0) NA_real_ else a / b
  c(accuracy = mean(y == predicted), brier = mean((y - p)^2),
    log_loss = -mean(y * log(p) + (1-y) * log(1-p)),
    precision = safe_ratio(sum(y == 1 & predicted == 1), sum(predicted == 1)),
    recall = safe_ratio(sum(y == 1 & predicted == 1), sum(y == 1)))
}

fit_scaler <- function(x) {
  x <- as.matrix(x)
  stopifnot(all(is.finite(x)))
  s <- apply(x, 2, sd)
  s[!is.finite(s) | s == 0] <- 1
  list(center = colMeans(x), scale = s)
}

apply_scaler <- function(x, scaler) {
  x <- as.matrix(x)
  stopifnot(ncol(x) == length(scaler$center), all(is.finite(x)))
  sweep(sweep(x, 2, scaler$center, "-"), 2, scaler$scale, "/")
}

# Known simulation for high-dimensional prediction: correlated features, sparse signal.
simulate_features <- function(seed = 432, n = 160, p = 24) {
  stopifnot(p >= 5)
  set.seed(seed)
  latent <- matrix(rnorm(n * 5), n, 5)
  x <- sapply(seq_len(p), function(j) latent[, 1 + (j-1) %% 5] + rnorm(n, 0, .5))
  colnames(x) <- paste0("x", seq_len(p))
  y <- 2 * latent[,1] - latent[,2] + rnorm(n)
  list(x = x, y = y)
}

# Closed-form normal-mean BF with known sampling SE, for transparent prior sensitivity.
normal_mean_bf <- function(estimate, se, prior_sd) {
  stopifnot(se > 0, all(prior_sd > 0))
  exp(dnorm(estimate, 0, sqrt(se^2 + prior_sd^2), log = TRUE) -
        dnorm(estimate, 0, se, log = TRUE))
}
