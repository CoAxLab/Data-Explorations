# Run deliberately during environment setup, never inside lessons.
packages <- c("IRkernel", "jsonlite", "ggplot2", "tidyverse", "lme4", "glmnet", "pls", "MASS", "class", "rpart")
missing <- packages[!vapply(packages, requireNamespace, logical(1), quietly=TRUE)]
if (length(missing)) install.packages(missing, repos="https://cloud.r-project.org")
prefix <- Sys.getenv("JUPYTER_PREFIX", unset=file.path(getwd(),".venv"))
stopifnot(dir.exists(prefix))
Sys.setenv(PATH=paste(file.path(prefix,"bin"),Sys.getenv("PATH"),sep=.Platform$path.sep))
IRkernel::installspec(user=FALSE,prefix=prefix)
cat("R kernel registered in",prefix,"\n")
sessionInfo()
