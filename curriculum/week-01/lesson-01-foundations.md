# Lesson 01 — Mathematical Foundations for ML
**Time:** 60–75 min · **Status:** Introduced, not assessed

## Objectives
Distinguish inputs, targets, parameters and predictions; evaluate functions; interpret slope/intercept; understand exponents, logarithms and summation; connect them to ML.

## 1. A model as a function
\[
\hat y=wx+b
\]
`x` is an input feature, `w` is a weight/parameter, `b` is bias/intercept, and `ŷ` is prediction. `y` is the actual target. For `w=5`, `b=20`, `x=10`, prediction is `5(10)+20=70`. A hyperparameter (e.g. learning rate) is configured outside the learned model parameters.

A function maps inputs to outputs: `f(x)=5x+20`, so `f(10)=70`. A parameterized model is `ŷ=f(x; θ)`, where θ represents parameters.

## 2. Slope and intercept
For `f(x)=2x+1`, slope 2 means output rises by 2 whenever x rises by 1; intercept 1 means `f(0)=1`. In a one-feature linear model, weight acts like slope and bias like intercept.

## 3. Exponents and loss
`2³ = 2×2×2 = 8`. Squared prediction error is `(y-ŷ)²`; squaring makes error non-negative and gives larger errors greater influence.
\[
MSE=\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2
\]

## 4. Logarithms
A logarithm asks which exponent gives a number: `2³=8` means `log₂(8)=3`. Logs appear in log loss, cross-entropy, likelihood and probability.

## 5. Summation
`Σ` means add a sequence. For `x=[2,4,6,8]`, `Σᵢ₌₁⁴ xᵢ = 2+4+6+8 = 20`. Mean is `x̄=(1/n)Σxᵢ`, here 20/4=5.

## 6. Python / NumPy
```python
import numpy as np
x = np.array([10, 20, 30, 40])
w, b = 5, 20
y_pred = w * x + b
print(y_pred)       # [70 120 170 220]
print(np.mean(y_pred))  # 145.0
```
The same parameters are applied elementwise to a batch. They are manually chosen, not trained.

## 7. Practice — attempt before asking for solutions
1. For `f(x)=3x+5`, calculate `f(4)`.
2. In `ŷ=wx+b`, identify input and parameters.
3. Explain why `log₂(8)=3`.
4. Calculate the sum of `[2,5,7]`.
5. Why does MSE square errors?
6. Explain slope and intercept in your own words.
7. Implement `f(x)=4x+50` on `[2,4,6,8,10]` with NumPy and calculate the mean.

## Reflection
Explain from memory: what is a function; input vs parameter; what a weight does; what sigma notation means; where exponents/logs appear in ML.

## Completion
Practice attempted, at least three concepts explained in the learner's own words, NumPy exercise complete, and feedback received. Reading alone is not mastery.
