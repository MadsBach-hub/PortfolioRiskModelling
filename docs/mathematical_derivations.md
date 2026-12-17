# Mathematical Derivations

This document presents the mathematical foundations and
theoretical derivations underlying the project.

Particular emphasis is placed on the asymptotic properties
of sample quantiles, which provide a theoretical framework
for understanding the statistical uncertainty of Monte Carlo
Value at Risk estimators.

## 1. Mathematical Definitions of Risk Measures

Let $R$ denote the random return of a financial portfolio
with initial value $V_0 > 0$. The corresponding monetary
loss is defined by

$$
L = -V_0 R.
$$

Under this convention, positive values of $L$ represent
financial losses.

### Value at Risk

For a confidence level $\alpha \in (0,1)$, Value at Risk
is defined as the generalized quantile

$$
\operatorname{VaR}_{\alpha}(L)
= \inf \{x \in \mathbb{R} : F_L(x) \geq \alpha\},
$$

where $F_L$ denotes the cumulative distribution function
of $L$.

If $F_L$ is continuous and strictly increasing, then

$$
\operatorname{VaR}_{\alpha}(L)
= F_L^{-1}(\alpha).
$$

### Expected Shortfall

For an integrable loss variable, Expected Shortfall is
defined by

$$
\operatorname{ES}_{\alpha}(L)
= \frac{1}{1-\alpha}
\int_{\alpha}^{1}
\operatorname{VaR}_{u}(L)\,du.
$$

For a continuous loss distribution, this admits the
conditional expectation representation

$$
\operatorname{ES}_{\alpha}(L)
= \mathbb{E}
\left[L \mid L \geq
\operatorname{VaR}_{\alpha}(L)\right].
$$

While VaR describes a threshold for extreme losses,
ES describes their expected severity beyond that threshold.

## 2. Portfolio Mean and Variance

Let

$$
\mathbf{R} = (R_1,\ldots,R_d)^{\mathsf T}
$$

be a random vector of asset returns with finite second
moments, mean vector

$$
\mu = \mathbb{E}[\mathbf{R}]
$$

and covariance matrix

$$
\Sigma =
\mathbb{E}\left[
(\mathbf{R}-\mu)
(\mathbf{R}-\mu)^{\mathsf T}
\right].
$$

For a deterministic portfolio weight vector
$\mathbf{w} \in \mathbb{R}^d$ satisfying

$$
\sum_{j=1}^{d} w_j = 1,
$$

the portfolio return is

$$
R_p = \mathbf{w}^{\mathsf T}\mathbf{R}.
$$

By linearity of expectation,

$$
\mathbb{E}[R_p]
= \mathbf{w}^{\mathsf T}\mu.
$$

Furthermore,

$$
\begin{aligned}
\operatorname{Var}(R_p)
&= \mathbb{E}\left[
\left(\mathbf{w}^{\mathsf T}
(\mathbf{R}-\mu)\right)^2
\right] \\
&= \mathbf{w}^{\mathsf T}
\mathbb{E}\left[
(\mathbf{R}-\mu)
(\mathbf{R}-\mu)^{\mathsf T}
\right]\mathbf{w} \\
&= \mathbf{w}^{\mathsf T}\Sigma\mathbf{w}.
\end{aligned}
$$

If the asset returns are jointly normally distributed,
then the portfolio return is also normally distributed:

$$
R_p \sim \mathcal{N}
\left(
\mathbf{w}^{\mathsf T}\mu,
\mathbf{w}^{\mathsf T}\Sigma\mathbf{w}
\right).
$$

### The Two-Asset Case

For two assets with standard deviations $\sigma_1$ and
$\sigma_2$ and correlation coefficient $\rho$, the
portfolio variance becomes

$$
\sigma_p^2 =
w_1^2\sigma_1^2 +
w_2^2\sigma_2^2 +
2w_1w_2\rho\sigma_1\sigma_2.
$$

For strictly positive weights and marginal standard
deviations,

$$
\frac{\partial \sigma_p^2}{\partial \rho}
= 2w_1w_2\sigma_1\sigma_2 > 0.
$$

Consequently, portfolio variance increases with asset
correlation.

At perfect negative correlation, the portfolio variance
reduces to

$$
\sigma_p^2 =
(w_1\sigma_1-w_2\sigma_2)^2.
$$

Thus, perfect negative correlation eliminates portfolio
variance if and only if

$$
w_1\sigma_1 = w_2\sigma_2.
$$

These results provide the theoretical foundation for
the numerical investigation of correlation and
portfolio diversification.

## 3. Analytical Risk Measures under Normal Returns

Suppose that the portfolio return satisfies

$$
R \sim \mathcal{N}(\mu,\sigma^2),
\qquad \sigma > 0.
$$

Since $L=-V_0R$, the loss distribution is

$$
L \sim \mathcal{N}(-V_0\mu,V_0^2\sigma^2).
$$

Let $\Phi$ and $\phi$ denote the cumulative distribution
function and probability density function of the standard
normal distribution, respectively, and define

$$
z_{\alpha} = \Phi^{-1}(\alpha).
$$

### Value at Risk

By the quantile transformation for location-scale
distributions,

$$
\boxed{
\operatorname{VaR}_{\alpha}(L)
= -V_0\mu + V_0\sigma z_{\alpha}.
}
$$

### Expected Shortfall

By symmetry of the standard normal distribution, the loss
variable admits the representation in distribution

$$
L \overset{d}{=} -V_0\mu + V_0\sigma Z,
\qquad Z \sim \mathcal{N}(0,1).
$$

Consequently,

$$
\begin{aligned}
\operatorname{ES}_{\alpha}(L)
&= -V_0\mu +
V_0\sigma\mathbb{E}[Z \mid Z \geq z_{\alpha}] \\
&= -V_0\mu +
\frac{V_0\sigma}{1-\alpha}
\int_{z_{\alpha}}^{\infty} z\phi(z)\,dz.
\end{aligned}
$$

Using the identity

$$
\phi'(z)=-z\phi(z),
$$

we obtain

$$
\begin{aligned}
\int_{z_{\alpha}}^{\infty} z\phi(z)\,dz
&= -\int_{z_{\alpha}}^{\infty}\phi'(z)\,dz \\
&= \phi(z_{\alpha}).
\end{aligned}
$$

Therefore,

$$
\boxed{
\operatorname{ES}_{\alpha}(L)
= -V_0\mu +
V_0\sigma\frac{\phi(z_{\alpha})}{1-\alpha}.
}
$$

## 4. Analytical Risk Measures under Student's t Returns

Suppose that the portfolio return admits the representation

$$
R = \mu + sT_{\nu},
$$

where $s>0$ is a scale parameter and $T_{\nu}$ follows
a standard Student's t distribution with $\nu$ degrees
of freedom.

Throughout this section, assume $\nu>1$, ensuring that
the first absolute moment is finite.

The probability density function of $T_{\nu}$ is

$$
f_{\nu}(t)
=
c_{\nu}
\left(1+\frac{t^2}{\nu}\right)^{-(\nu+1)/2},
$$

where

$$
c_{\nu}
=
\frac{\Gamma((\nu+1)/2)}
{\sqrt{\nu\pi}\,\Gamma(\nu/2)}.
$$

Let $F_{\nu}$ denote the corresponding cumulative
distribution function and define

$$
q_{\alpha}=F_{\nu}^{-1}(\alpha).
$$

### Value at Risk

By symmetry of the Student's t distribution,

$$
L \overset{d}{=} -V_0\mu + V_0sT_{\nu}.
$$

It follows that

$$
\boxed{
\operatorname{VaR}_{\alpha}(L)
= -V_0\mu + V_0s q_{\alpha}.
}
$$

### Expected Shortfall

Using the conditional expectation representation,

$$
\operatorname{ES}_{\alpha}(L)
=
-V_0\mu +
\frac{V_0s}{1-\alpha}
\int_{q_{\alpha}}^{\infty} t f_{\nu}(t)\,dt.
$$

To evaluate the integral, observe that

$$
\frac{d}{dt}
\left(1+\frac{t^2}{\nu}\right)^{-(\nu-1)/2}
=
-\frac{\nu-1}{\nu}
t\left(1+\frac{t^2}{\nu}\right)^{-(\nu+1)/2}.
$$

Since $\nu>1$, integration yields

$$
\begin{aligned}
\int_{q_{\alpha}}^{\infty} t f_{\nu}(t)\,dt
&=
\frac{c_{\nu}\nu}{\nu-1}
\left(1+\frac{q_{\alpha}^2}{\nu}\right)^{-(\nu-1)/2} \\
&=
\frac{\nu+q_{\alpha}^2}{\nu-1}
f_{\nu}(q_{\alpha}).
\end{aligned}
$$

Substituting this expression into the formula for
Expected Shortfall gives

$$
\boxed{
\operatorname{ES}_{\alpha}(L)
=
-V_0\mu +
V_0s
\frac{(\nu+q_{\alpha}^2)f_{\nu}(q_{\alpha})}
{(\nu-1)(1-\alpha)}.
}
$$

### Variance Normalization

For $\nu>2$, the variance of a standard Student's t
random variable is

$$
\operatorname{Var}(T_{\nu})
= \frac{\nu}{\nu-2}.
$$

Hence,

$$
\operatorname{Var}(R)
= s^2\frac{\nu}{\nu-2}.
$$

To construct Student's t returns with a prescribed
standard deviation $\sigma$, choose

$$
\boxed{
s=\sigma\sqrt{\frac{\nu-2}{\nu}}.
}
$$

This normalization ensures that

$$
\mathbb{E}[R]=\mu,
\qquad
\operatorname{Var}(R)=\sigma^2.
$$

It therefore allows the normal and Student's t
distributions to be compared under identical means
and variances, isolating the effect of distributional
shape on the resulting risk measures.

## 5. Order Statistics and the Beta Distribution

Let $X_1,\ldots,X_n$ be independent and identically
distributed random variables with a continuous and strictly
increasing cumulative distribution function $F$.

Denote the corresponding order statistics by

$$
X_{1:n} \leq X_{2:n} \leq \cdots \leq X_{n:n}.
$$

For a fixed $p \in (0,1)$, define the population quantile

$$
x_p = F^{-1}(p).
$$

We investigate the order statistic $X_{i_n:n}$ as an
estimator of $x_p$, where the sequence of indices satisfies

$$
\frac{i_n}{n}=p+O(n^{-1}).
$$

For notational convenience, write $i=i_n$.

### Probability Integral Transformation

Define

$$
Y_j=F(X_j), \qquad j=1,\ldots,n.
$$

By the probability integral transformation,

$$
Y_1,\ldots,Y_n
\overset{\mathrm{iid}}{\sim}
\operatorname{Uniform}(0,1).
$$

Since $F$ is strictly increasing, it preserves the
ordering of the observations. Consequently,

$$
Y_{i:n}=F(X_{i:n}).
$$

Writing $G=F^{-1}$, we therefore have

$$
X_{i:n}=G(Y_{i:n}).
$$

This representation allows us to study the order
statistics of a general distribution through those
of the uniform distribution.

### Distribution of Uniform Order Statistics

For $y \in (0,1)$, the event $Y_{i:n}\leq y$ occurs
if and only if at least $i$ observations are less
than or equal to $y$.

Since

$$
\sum_{j=1}^{n}\mathbf{1}_{\{Y_j\leq y\}}
\sim \operatorname{Binomial}(n,y),
$$

we obtain

$$
\mathbb{P}(Y_{i:n}\leq y)
=
\sum_{k=i}^{n}
\binom{n}{k}y^k(1-y)^{n-k}.
$$

Differentiating with respect to $y$ gives the density

$$
f_{Y_{i:n}}(y)
=
\frac{n!}{(i-1)!(n-i)!}
y^{i-1}(1-y)^{n-i}.
$$

Recognizing this as a beta density yields

$$
\boxed{
Y_{i:n}\sim\operatorname{Beta}(i,n+1-i).
}
$$

### Exact Moments

Using the standard moment formulas for the beta
distribution,

$$
\mathbb{E}[Y_{i:n}]
=
\frac{i}{n+1}
$$

and

$$
\operatorname{Var}(Y_{i:n})
=
\frac{i(n+1-i)}{(n+1)^2(n+2)}.
$$

Under the assumption

$$
\frac{i}{n}=p+O(n^{-1}),
$$

it follows that

$$
\mathbb{E}[Y_{i:n}]-p=O(n^{-1})
$$

and

$$
\boxed{
\lim_{n\to\infty}
n\operatorname{Var}(Y_{i:n})
=p(1-p).
}
$$

Furthermore, by the bias-variance decomposition,

$$
\begin{aligned}
n\mathbb{E}[(Y_{i:n}-p)^2]
&=
n\operatorname{Var}(Y_{i:n}) \\
&\quad+
n(\mathbb{E}[Y_{i:n}]-p)^2.
\end{aligned}
$$

Consequently,

$$
\boxed{
\lim_{n\to\infty}
n\mathbb{E}[(Y_{i:n}-p)^2]
=p(1-p).
}
$$

In particular, $Y_{i:n}$ converges to $p$ in mean
square and hence in probability.

## 6. Asymptotic Normality of Sample Quantiles

### Asymptotic Normality of Uniform Order Statistics

For a fixed $t\in\mathbb{R}$, define

$$
y_n=p+\frac{t}{\sqrt{n}}.
$$

For sufficiently large $n$, we have $y_n\in(0,1)$.

Using the binomial representation established in the
preceding section,

$$
\begin{aligned}
\mathbb{P}\left(
\sqrt{n}(Y_{i:n}-p)\leq t
\right)
&=
\mathbb{P}(Y_{i:n}\leq y_n) \\
&=
\mathbb{P}(B_n\geq i),
\end{aligned}
$$

where

$$
B_n\sim\operatorname{Binomial}(n,y_n).
$$

Standardizing the binomial random variable gives

$$
\mathbb{P}(B_n\geq i)
=
\mathbb{P}\left(
\frac{B_n-ny_n}{\sqrt{ny_n(1-y_n)}}
\geq
\frac{i-ny_n}{\sqrt{ny_n(1-y_n)}}
\right).
$$

Since $y_n\to p\in(0,1)$, the central limit theorem
for the binomial sequence yields

$$
\frac{B_n-ny_n}{\sqrt{ny_n(1-y_n)}}
\xrightarrow{d}\mathcal{N}(0,1).
$$

Moreover, the index assumption implies

$$
i=np+O(1).
$$

Hence,

$$
\begin{aligned}
\frac{i-ny_n}{\sqrt{ny_n(1-y_n)}}
&=
\frac{-t\sqrt{n}+O(1)}
{\sqrt{ny_n(1-y_n)}} \\
&\longrightarrow
-\frac{t}{\sqrt{p(1-p)}}.
\end{aligned}
$$

By continuity and symmetry of the limiting normal
distribution,

$$
\begin{aligned}
\lim_{n\to\infty}
\mathbb{P}\left(
\sqrt{n}(Y_{i:n}-p)\leq t
\right)
&=
1-\Phi\left(
-\frac{t}{\sqrt{p(1-p)}}
\right) \\
&=
\Phi\left(
\frac{t}{\sqrt{p(1-p)}}
\right).
\end{aligned}
$$

We conclude that

$$
\boxed{
\sqrt{n}(Y_{i:n}-p)
\xrightarrow{d}
\mathcal{N}(0,p(1-p)).
}
$$

### Extension to General Order Statistics

Suppose additionally that $F$ is differentiable at
$x_p=F^{-1}(p)$, with

$$
f(x_p)=F'(x_p)>0.
$$

The inverse function $G=F^{-1}$ is then differentiable
at $p$, with

$$
G'(p)=\frac{1}{f(x_p)}.
$$

Recall that

$$
X_{i:n}=G(Y_{i:n})
$$

and

$$
x_p=G(p).
$$

Applying the delta method to the asymptotic normality
of $Y_{i:n}$ gives

$$
\sqrt{n}(G(Y_{i:n})-G(p))
\xrightarrow{d}
\mathcal{N}
\left(0,G'(p)^2p(1-p)\right).
$$

Substituting the derivative of the inverse distribution
function yields the quantile central limit theorem:

$$
\boxed{
\sqrt{n}(X_{i:n}-x_p)
\xrightarrow{d}
\mathcal{N}
\left(
0,\frac{p(1-p)}{f(x_p)^2}
\right).
}
$$

### The Question of Moment Convergence

The quantile central limit theorem establishes
convergence in distribution. However, convergence
in distribution does not generally imply convergence
of moments.

In particular, the preceding result alone does not
establish that

$$
\lim_{n\to\infty}
n\operatorname{Var}(X_{i:n})
=
\frac{p(1-p)}{f(x_p)^2}.
$$

Establishing this stronger result requires additional
control over the tail behaviour of the order statistics.

The following section provides a proof under suitable
growth and regularity assumptions on the inverse
distribution function.

## 7. Asymptotic Variance and Moment Convergence

The quantile central limit theorem does not, by itself,
justify the convergence of rescaled variances.

To establish this convergence, we develop a stronger
approximation of the order statistic by controlling the
linearization remainder of the inverse distribution function
in mean square.

### Theorem

Retain the assumptions and notation of Sections 5 and 6.

Suppose additionally that the inverse distribution function
$G=F^{-1}$ satisfies the polynomial growth condition

$$
|G(y)| \leq C y^{-q}(1-y)^{-q},
\qquad y\in(0,1),
$$

for some constants $C>0$ and $q>0$.

Then

$$
\boxed{
\lim_{n\to\infty}
n\operatorname{Var}(X_{i:n})
=
\frac{p(1-p)}{f(x_p)^2}.
}
$$

In fact, we establish the stronger second-moment result

$$
\boxed{
\lim_{n\to\infty}
n\mathbb{E}[(X_{i:n}-x_p)^2]
=
\frac{p(1-p)}{f(x_p)^2}.
}
$$

### Proof

#### Step 1: Linearization of the Inverse Distribution Function

Since $G$ is differentiable at $p$, we may write

$$
G(y)=G(p)+G'(p)(y-p)+r(y),
$$

where

$$
\lim_{y\to p}\frac{r(y)}{y-p}=0.
$$

Define the random remainder

$$
R_{i:n}
=
G(Y_{i:n})-G(p)-G'(p)(Y_{i:n}-p).
$$

Using the representation of general order statistics
through uniform order statistics, we obtain

$$
X_{i:n}-x_p
=
G'(p)(Y_{i:n}-p)+R_{i:n}.
$$

The central objective is to establish that

$$
\boxed{
\lim_{n\to\infty}
n\mathbb{E}[R_{i:n}^2]=0.
}
$$

This will allow us to transfer the exact asymptotic
second-moment behaviour of uniform order statistics
to general order statistics.

#### Step 2: Uniform Bounds on Negative Beta Moments

Recall that

$$
Y_{i:n}\sim\operatorname{Beta}(i,n+1-i).
$$

For any fixed positive integer $m$, and sufficiently
large $n$ such that $i>m$, the beta moment formula gives

$$
\begin{aligned}
\mathbb{E}[Y_{i:n}^{-m}]
&=
\frac{B(i-m,n+1-i)}
{B(i,n+1-i)} \\
&=
\frac{\Gamma(i-m)\Gamma(n+1)}
{\Gamma(i)\Gamma(n+1-m)} \\
&=
\prod_{k=1}^{m}
\frac{n+1-k}{i-k}.
\end{aligned}
$$

Since $i/n\to p$, it follows that

$$
\lim_{n\to\infty}
\mathbb{E}[Y_{i:n}^{-m}]
=p^{-m}.
$$

Similarly, using the symmetry of the beta distribution,

$$
\lim_{n\to\infty}
\mathbb{E}[(1-Y_{i:n})^{-m}]
=(1-p)^{-m}.
$$

Consequently, both negative moments are uniformly
bounded for sufficiently large $n$.

The same boundedness holds for any fixed real exponent
$a>0$. Indeed, choosing an integer $m\geq a$, we have

$$
y^{-a}\leq y^{-m},
\qquad y\in(0,1).
$$

An analogous argument applies to $(1-y)^{-a}$.

By the polynomial growth assumption,

$$
|G(Y_{i:n})|^4
\leq
C^4Y_{i:n}^{-4q}(1-Y_{i:n})^{-4q}.
$$

Applying the Cauchy-Schwarz inequality yields

$$
\begin{aligned}
\mathbb{E}[|G(Y_{i:n})|^4]
&\leq C^4
\mathbb{E}\left[
Y_{i:n}^{-4q}(1-Y_{i:n})^{-4q}
\right] \\
&\leq C^4
\left(\mathbb{E}[Y_{i:n}^{-8q}]\right)^{1/2}
\left(\mathbb{E}[(1-Y_{i:n})^{-8q}]\right)^{1/2}.
\end{aligned}
$$

The preceding negative moment bounds therefore imply
that there exist constants $K>0$ and $n_0$ such that

$$
\sup_{n\geq n_0}
\mathbb{E}[|G(Y_{i:n})|^4]\leq K.
$$

Since $Y_{i:n}\in(0,1)$, the remaining terms in the
definition of $R_{i:n}$ are bounded.

Using the inequality

$$
|a+b+c|^4
\leq 27(|a|^4+|b|^4+|c|^4),
$$

we conclude that, for some constant $K_R>0$,

$$
\boxed{
\sup_{n\geq n_0}
\mathbb{E}[R_{i:n}^4]\leq K_R.
}
$$

#### Step 3: Exponential Concentration

Fix

$$
0<\delta<\min(p,1-p).
$$

We seek an exponential bound on

$$
\mathbb{P}(|Y_{i:n}-p|\geq\delta).
$$

First, consider the lower tail. By the binomial
representation,

$$
\mathbb{P}(Y_{i:n}\leq p-\delta)
=
\mathbb{P}(B_n^-\geq i),
$$

where

$$
B_n^-\sim\operatorname{Binomial}(n,p-\delta).
$$

Since $i/n\to p$, for sufficiently large $n$,

$$
\frac{i}{n}\geq p-\frac{\delta}{2}.
$$

Consequently,

$$
\begin{aligned}
\mathbb{P}(B_n^-\geq i)
&=
\mathbb{P}\left(
\frac{B_n^-}{n}-(p-\delta)
\geq \frac{i}{n}-(p-\delta)
\right) \\
&\leq
\mathbb{P}\left(
\frac{B_n^-}{n}-(p-\delta)
\geq\frac{\delta}{2}
\right).
\end{aligned}
$$

Applying Hoeffding's inequality gives

$$
\mathbb{P}(Y_{i:n}\leq p-\delta)
\leq
\exp\left(-\frac{n\delta^2}{2}\right).
$$

For the upper tail, continuity of the uniform
distribution gives

$$
\mathbb{P}(Y_{i:n}\geq p+\delta)
=
\mathbb{P}(B_n^+\leq i-1),
$$

where

$$
B_n^+\sim\operatorname{Binomial}(n,p+\delta).
$$

For sufficiently large $n$,

$$
\frac{i-1}{n}\leq p+\frac{\delta}{2}.
$$

Therefore,

$$
\begin{aligned}
\mathbb{P}(B_n^+\leq i-1)
&=
\mathbb{P}\left(
(p+\delta)-\frac{B_n^+}{n}
\geq (p+\delta)-\frac{i-1}{n}
\right) \\
&\leq
\mathbb{P}\left(
(p+\delta)-\frac{B_n^+}{n}
\geq\frac{\delta}{2}
\right).
\end{aligned}
$$

Another application of Hoeffding's inequality yields

$$
\mathbb{P}(Y_{i:n}\geq p+\delta)
\leq
\exp\left(-\frac{n\delta^2}{2}\right).
$$

Combining the two bounds, we obtain

$$
\boxed{
\mathbb{P}(|Y_{i:n}-p|\geq\delta)
\leq
2\exp\left(-\frac{n\delta^2}{2}\right)
}
$$

for sufficiently large $n$.

Thus, the probability that the uniform order statistic
lies outside any fixed neighbourhood of $p$ decreases
exponentially with sample size.

#### Step 4: Mean-Square Control of the Remainder

Let $\varepsilon>0$ be arbitrary.

By differentiability of $G$ at $p$, there exists

$$
0<\delta<\min(p,1-p)
$$

such that

$$
|r(y)|\leq\varepsilon|y-p|
$$

whenever $|y-p|<\delta$.

Define the event

$$
A_n=\{|Y_{i:n}-p|<\delta\}.
$$

We decompose the rescaled second moment as

$$
\begin{aligned}
n\mathbb{E}[R_{i:n}^2]
&=
n\mathbb{E}[R_{i:n}^2\mathbf{1}_{A_n}] \\
&\quad+
n\mathbb{E}[R_{i:n}^2\mathbf{1}_{A_n^c}].
\end{aligned}
$$

On $A_n$, the differentiability bound implies

$$
|R_{i:n}|
\leq\varepsilon|Y_{i:n}-p|.
$$

Hence,

$$
\begin{aligned}
n\mathbb{E}[R_{i:n}^2\mathbf{1}_{A_n}]
&\leq
\varepsilon^2 n
\mathbb{E}[(Y_{i:n}-p)^2\mathbf{1}_{A_n}] \\
&\leq
\varepsilon^2 n
\mathbb{E}[(Y_{i:n}-p)^2].
\end{aligned}
$$

By the second-moment convergence established in Section 5,

$$
\limsup_{n\to\infty}
n\mathbb{E}[R_{i:n}^2\mathbf{1}_{A_n}]
\leq
\varepsilon^2p(1-p).
$$

On the complementary event, we apply the Cauchy-Schwarz
inequality:

$$
\begin{aligned}
n\mathbb{E}[R_{i:n}^2\mathbf{1}_{A_n^c}]
&\leq
n\left(\mathbb{E}[R_{i:n}^4]\right)^{1/2}
\left(\mathbb{P}(A_n^c)\right)^{1/2} \\
&\leq
n\sqrt{2K_R}
\exp\left(-\frac{n\delta^2}{4}\right).
\end{aligned}
$$

Since exponential decay dominates polynomial growth,

$$
\lim_{n\to\infty}
n\mathbb{E}[R_{i:n}^2\mathbf{1}_{A_n^c}]
=0.
$$

Combining the two contributions gives

$$
0\leq
\limsup_{n\to\infty}
n\mathbb{E}[R_{i:n}^2]
\leq
\varepsilon^2p(1-p).
$$

Since $\varepsilon>0$ was arbitrary, we conclude that

$$
\boxed{
\lim_{n\to\infty}
n\mathbb{E}[R_{i:n}^2]=0.
}
$$

#### Step 5: Asymptotic Second-Moment and Variance Convergence

Recall the decomposition

$$
X_{i:n}-x_p
=
G'(p)(Y_{i:n}-p)+R_{i:n}.
$$

Squaring and taking expectations yields

$$
\begin{aligned}
n\mathbb{E}[(X_{i:n}-x_p)^2]
&=
G'(p)^2 n\mathbb{E}[(Y_{i:n}-p)^2] \\
&\quad+
2G'(p)n\mathbb{E}[(Y_{i:n}-p)R_{i:n}] \\
&\quad+
n\mathbb{E}[R_{i:n}^2].
\end{aligned}
$$

The first term converges to

$$
G'(p)^2p(1-p).
$$

The third term converges to zero by Step 4.

For the cross term, the Cauchy-Schwarz inequality gives

$$
\begin{aligned}
n\left|
\mathbb{E}[(Y_{i:n}-p)R_{i:n}]
\right|
&\leq
\left(n\mathbb{E}[(Y_{i:n}-p)^2]\right)^{1/2} \\
&\quad\cdot
\left(n\mathbb{E}[R_{i:n}^2]\right)^{1/2}.
\end{aligned}
$$

The first factor converges to $\sqrt{p(1-p)}$,
while the second converges to zero.

Consequently,

$$
\lim_{n\to\infty}
n\mathbb{E}[(X_{i:n}-x_p)^2]
=
G'(p)^2p(1-p).
$$

It remains to control the bias of the order statistic.

Taking expectations in the linearization gives

$$
\mathbb{E}[X_{i:n}]-x_p
=
G'(p)(\mathbb{E}[Y_{i:n}]-p)
+\mathbb{E}[R_{i:n}].
$$

Since

$$
\mathbb{E}[Y_{i:n}]-p=O(n^{-1}),
$$

the first term vanishes after multiplication by
$\sqrt{n}$.

Furthermore, by the Cauchy-Schwarz inequality,

$$
\sqrt{n}|\mathbb{E}[R_{i:n}]|
\leq
\left(n\mathbb{E}[R_{i:n}^2]\right)^{1/2}
\longrightarrow 0.
$$

Therefore,

$$
\sqrt{n}(\mathbb{E}[X_{i:n}]-x_p)
\longrightarrow 0.
$$

Using the bias-variance decomposition,

$$
\begin{aligned}
n\operatorname{Var}(X_{i:n})
&=
n\mathbb{E}[(X_{i:n}-x_p)^2] \\
&\quad-
n(\mathbb{E}[X_{i:n}]-x_p)^2.
\end{aligned}
$$

We conclude that

$$
\lim_{n\to\infty}
n\operatorname{Var}(X_{i:n})
=
G'(p)^2p(1-p).
$$

Finally, substituting

$$
G'(p)=\frac{1}{f(x_p)}
$$

establishes the desired result:

$$
\boxed{
\lim_{n\to\infty}
n\operatorname{Var}(X_{i:n})
=
\frac{p(1-p)}{f(x_p)^2}.
}
$$

This completes the proof.

## 8. Applicability to Normal and Student's t Distributions

To apply the asymptotic variance theorem to the distributions
considered in our Monte Carlo experiments, we must verify
the polynomial growth assumption on the inverse distribution
function.

### A Sufficient Moment Condition

Suppose that $X$ has a continuous and strictly increasing
distribution function $F$ and that

$$
M_r=\mathbb{E}[|X|^r]<\infty
$$

for some $r>0$.

Write $G=F^{-1}$.

If $G(y)>0$, Markov's inequality gives

$$
1-y
=\mathbb{P}(X\geq G(y))
\leq
\frac{M_r}{|G(y)|^r}.
$$

Consequently,

$$
|G(y)|\leq M_r^{1/r}(1-y)^{-1/r}.
$$

Similarly, if $G(y)<0$, we obtain

$$
y
=\mathbb{P}(X\leq G(y))
\leq
\frac{M_r}{|G(y)|^r},
$$

which implies

$$
|G(y)|\leq M_r^{1/r}y^{-1/r}.
$$

Combining these inequalities, including the trivial
case $G(y)=0$, yields

$$
\boxed{
|G(y)|
\leq
M_r^{1/r}y^{-1/r}(1-y)^{-1/r}.
}
$$

Thus, the existence of a finite absolute moment of
any positive order is sufficient to establish the
polynomial growth condition in Section 7.

### Verification for the Considered Distributions

The normal distribution has finite absolute moments
of every positive order.

The Student's t distribution with $\nu$ degrees of
freedom has finite absolute moments of order $r$
whenever $0 \lt r \lt \nu$.

In particular, both distributions considered in our
estimator variability experiments have finite first
absolute moments.

Choosing $r=1$ therefore establishes the polynomial
growth condition with $q=1$ for both distributions.

Furthermore, both distributions have continuous and
strictly positive densities on the real line.

Consequently, all assumptions of the asymptotic
variance theorem are satisfied.

### Application to Monte Carlo VaR Estimation

Let $F_L$ and $f_L$ denote the distribution function
and density of the monetary loss variable, respectively,
and define

$$
v_{\alpha}=F_L^{-1}(\alpha).
$$

For a VaR estimator constructed from the corresponding
order statistic of $N$ independent loss observations,
the asymptotic variance theorem yields

$$
\operatorname{Var}(\widehat{\operatorname{VaR}}_{\alpha})
\sim
\frac{\alpha(1-\alpha)}
{N f_L(v_{\alpha})^2}.
$$

The corresponding asymptotic standard deviation is

$$
\boxed{
\operatorname{SD}(\widehat{\operatorname{VaR}}_{\alpha})
\sim
\frac{\sqrt{\alpha(1-\alpha)}}
{\sqrt{N}f_L(v_{\alpha})}.
}
$$

This expression provides the theoretical predictions
against which the empirical estimator variability
is compared.

The numerical implementation uses NumPy's interpolated
sample quantile rather than a single order statistic.
Under the regularity conditions considered here,
this interpolation does not alter the leading-order
asymptotic variance.

![Estimator variability](../figures/estimator_variability.png)

The numerical results demonstrate close agreement
between the empirical VaR estimator standard deviations
and their theoretical asymptotic counterparts.

## 9. Acknowledgement and Reference

The investigation into moment convergence for order statistics
was informed by the following paper:

Wang, Deng and Li (2022). *On moment convergence for some
order statistics*. AIMS Mathematics, 7(9), 17061–17079.

[Read the original paper](https://doi.org/10.3934/math.2022938)

The proof presented in Section 7 was developed through a
separate investigation of the problem, combining the beta
distribution representation of uniform order statistics,
negative moment bounds, Hoeffding's inequality and
mean-square control of the linearization remainder.