# Experiment No: 06
# Title: Simple Linear Regression using mtcars — A car manufacturer wants to understand how the weight of a vehicle affects its fuel efficiency (predicting mpg based on wt)

# Simple Linear Regression using mtcars
data(mtcars)

model <- lm(mpg ~ wt, data=mtcars)
print(summary(model))

plot(mtcars$wt, mtcars$mpg,
     main="Weight vs Fuel Efficiency",
     xlab="Weight (1000 lbs)", ylab="Miles per Gallon",
     pch=19)

abline(model, col="red", lwd=2)

cat("Intercept:", coef(model)[1], "\n")
cat("Slope:", coef(model)[2], "\n")
cat("R-squared:", summary(model)$r.squared, "\n")

cat("Interpretation: As vehicle weight increases, MPG decreases.\n")
