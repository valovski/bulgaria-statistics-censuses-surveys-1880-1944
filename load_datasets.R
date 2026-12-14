# Quick R loader for:
# Historical Monographs, Micro-Censuses and Subnational Surveys of the Kingdom of Bulgaria (1880-1944)
#
# Usage:
#   source("load_datasets.R")
#   list_tables()
#   df <- load_table("economy_01_farms_machinery_16_okruzi_1926")
#   owid <- load_owid_national()

list_tables <- function(root = ".") {
  files <- sort(Sys.glob(file.path(root, "datasets", "*", "tables", "*.csv")))
  data.frame(
    layer = basename(dirname(dirname(files))),
    table = sub("\\.csv$", "", basename(files)),
    path  = files,
    stringsAsFactors = FALSE
  )
}

load_table <- function(name, root = ".") {
  tbls <- list_tables(root)
  key <- sub("\\.csv$", "", name)
  hit <- tbls$path[tbls$table == key]
  if (length(hit) == 0) stop(paste("Table not found:", name))
  read.csv(hit[1], fileEncoding = "UTF-8", na.strings = "", stringsAsFactors = FALSE)
}

load_owid_national <- function(root = ".") {
  read.csv(file.path(root, "exports", "owid_gapminder", "indicators_national_owid.csv"),
           fileEncoding = "UTF-8", na.strings = "", stringsAsFactors = FALSE)
}

load_gapminder_subnational <- function(root = ".") {
  read.csv(file.path(root, "exports", "owid_gapminder", "indicators_subnational_gapminder.csv"),
           fileEncoding = "UTF-8", na.strings = "", stringsAsFactors = FALSE)
}
