# Record the installed versions used by the active curriculum, including dependencies.
# This records an environment; it does not install/restore packages or validate a build.
roots <- c("IRkernel","jsonlite","ggplot2","tidyverse","lme4","glmnet","pls","MASS","class","rpart")
installed <- installed.packages()
deps <- tools::package_dependencies(roots,db=installed,which=c("Depends","Imports","LinkingTo"),recursive=TRUE)
needed <- sort(unique(c(roots,unlist(deps))))
needed <- setdiff(needed,"R")
stopifnot(all(needed %in% rownames(installed)))
needed <- needed[is.na(installed[needed,"Priority"]) | installed[needed,"Priority"]!="base"]
records <- setNames(lapply(needed,function(pkg) {
  direct <- tools::package_dependencies(pkg,db=installed,which=c("Depends","Imports","LinkingTo"))[[1]]
  requirements <- sort(intersect(direct,needed))
  list(Package=pkg,Version=unname(installed[pkg,"Version"]),Source="Repository",Repository="CRAN",Requirements=I(unname(requirements)))
}),needed)
lock <- list(R=list(Version=paste(R.version$major,R.version$minor,sep="."),Repositories=list(list(Name="CRAN",URL="https://cloud.r-project.org"))),Packages=records)
jsonlite::write_json(lock,"renv.lock",auto_unbox=TRUE,pretty=TRUE)
cat("Recorded",length(records),"packages\n")
