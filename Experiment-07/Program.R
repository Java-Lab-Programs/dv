# Experiment No: 07
# Title: Statistical Analysis and K-Means Clustering using the built-in Iris Dataset in R

# Statistical Analysis and K-Means Clustering
data(iris)
x <- iris[,1:4]

mode <- function(v) {
  u <- unique(v)
  u[which.max(tabulate(match(v,u)))]
}

cat("Mean:", mean(x$Sepal.Length), "\n")
cat("Median:", median(x$Sepal.Length), "\n")
cat("Mode:", mode(x$Sepal.Length), "\n")
cat("Std. Deviation:", sd(x$Sepal.Length), "\n")

set.seed(123)
km <- kmeans(x, 3)
print(km$centers)

plot(x$Sepal.Length, x$Petal.Length, col=km$cluster, pch=19,
     main="K-Means Clustering of Iris", xlab="Sepal Length",
     ylab="Petal Length")
