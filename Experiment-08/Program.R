# Experiment No: 08
# Title: Cartographic Maps and Geographical Visualization of Global Countries, Indian States, and Indian Districts in R

library(sf)
library(ggplot2)
library(rnaturalearth)
library(geodata)

world <- ne_countries(scale="medium", returnclass="sf")
plot(world["name"], main="World Map")

india <- gadm("IND", level=1, path=tempdir())
plot(india["NAME_1"], main="Indian States")

districts <- gadm("IND", level=2, path=tempdir())
plot(districts["NAME_2"], main="Indian Districts")
