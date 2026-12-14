# Experiment No: 05
# Title: Design and analyze an R program that utilizes probability distribution functions to calculate probabilities, generate distribution plots, and interpret statistical outcomes.

# Probability Distribution Functions in R
n <- 10; p <- 0.5
prob1 <- dbinom(5,n,p)
cat("Binomial P(X=5):",prob1,"\n")
x <- 0:n
plot(x,dbinom(x,n,p),type="h",main="Binomial Distribution",
     xlab="Successes",ylab="Probability")
mu <- 70; sd <- 10
prob2 <- pnorm(80,mu,sd)-pnorm(60,mu,sd)
cat("Normal P(60<X<80):",prob2,"\n")
x <- seq(40,100,0.1)
plot(x,dnorm(x,mu,sd),type="l",main="Normal Distribution",
     xlab="Value",ylab="Density")
cat("Interpretation: probabilities show the likelihood of the outcomes.")
