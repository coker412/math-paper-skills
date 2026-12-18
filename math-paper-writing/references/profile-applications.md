# Applying the optional profiles

These original examples illustrate writing choices. They are not quotations from the authors.

## Stanley: keep the counted object visible in the formula

Source decision: [Stanley profile](profile-stanley.md), S1 pp. 1–4 and S2 pp. 4–7. A generating function should retain its connection to the statistic being counted.

**Fixed content.** For n ≥ 0, let [n] = {1, …, n}, with [0] empty. Define F_n(q) = ∑_{A ⊆ [n]} q^{|A|}. Each element contributes 1 or q according to exclusion or inclusion; hence F_n(q) = (1 + q)ⁿ. For 0 ≤ k ≤ n, its qᵏ coefficient is the number of k-element subsets, namely binomial(n, k). Empty sum-of-elements conventions give F_0(q) = 1.

**Before**

> For n ≥ 0, write [n] = {1, …, n}, with [0] empty, and define F_n(q) = ∑_{A ⊆ [n]} q^{|A|}. We have F_n(q) = (1 + q)ⁿ and, for 0 ≤ k ≤ n, [qᵏ]F_n(q) = binomial(n, k), the number of k-element subsets. Indeed, each element contributes 1 if excluded and q if included. When n = 0 the only subset is empty, so F_0(q) = 1.

**After**

> For n ≥ 0, write [n] = {1, …, n}, with [0] empty. To record a subset A, assign weight q to each included element and weight 1 to each excluded element. Its weight is q^{|A|}, and the independent choices give F_n(q) := ∑_{A ⊆ [n]} q^{|A|} = (1 + q)ⁿ. Thus [qᵏ]F_n(q) counts the k-element subsets and equals binomial(n, k) for 0 ≤ k ≤ n. For n = 0, the unique empty subset has weight 1, giving F_0(q) = 1.

**变化：** 先解释乘积的每个因子代表什么，再读取系数。两段都有同样的组合解释；改动是顺序和连接，不是偷偷补进一个新证明。对熟悉这一编码的读者，原段也合适。

## Mumford: identify the distinction the example settles

Source decision: [Mumford profile](profile-mumford.md), M2 pp. 18–19. The example should separate the precise properties at issue. This elementary algebra example is newly constructed for the exercise; it is not taken from Mumford.

**Fixed content.** For a field k, set B = k[t, x]/(x² − t). As a k[t]-module, B is free with basis 1, x, so Spec B → Spec k[t] is finite flat of degree two. Its fiber at t = 0 has coordinate ring k[x]/(x²), which is nonreduced. Consequently a finite flat morphism may have a nonreduced fiber. No restriction on the characteristic is needed for these statements.

**Before**

> Let k be a field and B = k[t, x]/(x² − t). The elements 1, x form a k[t]-basis of B. Therefore Spec B → Spec k[t] is finite flat of degree two. The fiber at t = 0 has coordinate ring k[x]/(x²), which is nonreduced. This shows that a finite flat morphism may have a nonreduced fiber.

**After**

> A finite flat morphism may have a nonreduced fiber. For a field k, consider B = k[t, x]/(x² − t). The relation x² = t makes B free over k[t] with basis 1, x, so Spec B → Spec k[t] is finite flat of degree two. At t = 0, however, the fiber ring is k[x]/(x²): the class of x is nonzero and has square zero. Thus flatness here coexists with a nonreduced fiber.

**变化：** 先交代例子要区分的性质，再逐项验明。展开“非约化”的已有含义，没有宣称所有非零纤维分裂、光滑或相同。不要把这一局部选择推广成“代数几何文章都要先讲病态”。
