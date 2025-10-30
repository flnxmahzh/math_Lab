import numpy as np
import matplotlib.pyplot as plt
# 定义序列 (Define the sequence)
def x_n(n):
    a_n = (5*n - 7) / (2*n + 5)
    cosine_arg = (2 + (-1)**n) / 6 * np.pi
    return a_n * np.cos(cosine_arg)
# 生成数据 (Generate data)
n_values = np.arange(1, 101) # 前100个点 (First 100 points)
x_values = [x_n(n) for n in n_values]
# 计算理论值 (Calculate theoretical values)
sup_x = 5 * np.sqrt(3) / 4  # 上确界 (Supremum)
inf_x = -np.sqrt(3) / 7     # 下确界 (Infimum)
limsup_x = sup_x            # 上极限 (Limit superior)
liminf_x = 0                # 下极限 (Limit inferior)
# 1. 绘制原序列图形 (Plot the original sequence)
plt.figure(figsize=(12, 6))
plt.plot(n_values, x_values, 'bo', markersize=4, label='$x_n$')
plt.axhline(y=sup_x, color='r', linestyle='--', alpha=0.7, label=f'$\\sup x_n = {sup_x:.3f}$')
plt.axhline(y=inf_x, color='g', linestyle='--', alpha=0.7, label=f'$\\inf x_n = {inf_x:.3f}$')
plt.axhline(y=limsup_x, color='orange', linestyle='--', alpha=0.7, label=f'$\\limsup x_n = {limsup_x:.3f}$')
plt.axhline(y=liminf_x, color='purple', linestyle='--', alpha=0.7, label=f'$\\liminf x_n = {liminf_x:.3f}$')
plt.xlabel('n')
plt.ylabel('$x_n$')
plt.title('Sequence $x_n$ with Bounds and Limits')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
# 2. 标记出奇数项子列（收敛子列）(Mark the odd subsequence (convergent subsequence))
odd_n = n_values[::2]  # 奇数索引，对应n为奇数的项 (Odd indices, corresponding to terms where n is odd)
odd_x = [x_n(n) for n in odd_n]
plt.figure(figsize=(12, 6))
plt.plot(n_values, x_values, 'bo', markersize=4, alpha=0.5, label='$x_n$ (all)')
plt.plot(odd_n, odd_x, 'ro', markersize=4, label='$x_{2k-1}$ (odd n)')
plt.axhline(y=limsup_x, color='orange', linestyle='--', alpha=0.7, label=f'Limit of odd subsequence = {limsup_x:.3f}')
plt.xlabel('n')
plt.ylabel('$x_n$')
plt.title('Sequence $x_n$ with Converging Subsequence Highlighted')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
# 3. 验证子列极限定义 (以 ε = 0.01 为例) (Verify the definition of subsequence limit (taking ε = 0.01 as an example))
epsilon = 0.01
L = limsup_x # 奇数项子列的极限 (Limit of the odd subsequence)
# 根据分析法推导的公式找到 K0 (Find K0 according to the formula derived by analytical method)
k0_analytic = ( (39 * np.sqrt(3)) / (4 * epsilon) - 3 ) / 4
K0 = int(np.floor(k0_analytic)) + 1
print(f"For ε = {epsilon}, K0 calculated from the formula = {K0}")
# 生成从 K0 开始的奇数项子列 (100个点) (Generate odd subsequence starting from K0 (100 points))
start_k = max(1, K0)
odd_n_epsilon = np.arange(start_k, start_k + 100) * 2 - 1 # 生成奇数 n=2k-1 (Generate odd numbers n=2k-1)
odd_x_epsilon = [x_n(n) for n in odd_n_epsilon]
plt.figure(figsize=(12, 6))
plt.plot(odd_n_epsilon, odd_x_epsilon, 'ro', markersize=4, label=f'$x_{{2k-1}}$ for k ≥ {start_k}')
plt.axhline(y=L, color='orange', linestyle='-', alpha=0.9, label=f'Limit L = {L:.3f}')
plt.axhline(y=L + epsilon, color='orange', linestyle=':', alpha=0.5, label=f'L ± ε (ε={epsilon})')
plt.axhline(y=L - epsilon, color='orange', linestyle=':', alpha=0.5)
plt.fill_between(odd_n_epsilon, L - epsilon, L + epsilon, color='orange', alpha=0.1)
plt.xlabel('n (odd)')
plt.ylabel('$x_n$')
plt.title(f'Odd Subsequence After N0 (K0={K0}) for ε = {epsilon}')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
# 4. 验证上确界准则 (未达到的上确界) (Verify the supremum criterion (unattained supremum))
# 准则：对于任意 ε > 0，存在一项 x_m > sup x_n - ε (Criterion: For any ε > 0, there exists a term x_m > sup x_n - ε)
epsilon_sup = 0.01
threshold_sup = sup_x - epsilon_sup
# 在序列中寻找满足 x_m > sup - ε 的项 (Find a term in the sequence that satisfies x_m > sup - ε)
# 因为奇数项子列单调递增趋于sup，所以只要找足够大的奇数项即可 (Since the odd subsequence is monotonically increasing towards sup, just find a sufficiently large odd term)
# 我们找第一个满足条件的项 (We find the first term that satisfies the condition)
found_m = None
for m in range(1, 10001): # 在足够大的范围内查找 (Search within a sufficiently large range)
    if x_n(m) > threshold_sup:
        found_m = m
        break
print(f"For ε = {epsilon_sup}, found term x_{found_m} = {x_n(found_m):.5f} > {threshold_sup:.5f}")
# 在图上标记这个点 (Mark this point on the graph)
n_values = np.arange(800, 901)
x_values = [x_n(n) for n in n_values]
plt.figure(figsize=(12, 6))
plt.xlim(800, 901)
plt.ylim(2.1, 2.2)
plt.plot(n_values, x_values, 'bo', markersize=4, alpha=0.5, label='$x_n$')
plt.axhline(y=sup_x, color='r', linestyle='--', alpha=0.7, label=f'$\\sup x_n = {sup_x:.3f}$')
plt.axhline(y=threshold_sup, color='gray', linestyle=':', alpha=0.7, label=f'$\\sup x_n - ε = {threshold_sup:.3f}$')
if found_m:
    plt.plot(found_m, x_n(found_m), 's', color='red', markersize=8, markeredgewidth=2, markeredgecolor='darkred', fillstyle='none', label=f'$x_{{{found_m}}}$ > sup - ε')
plt.xlabel('n')
plt.ylabel('$x_n$')
plt.title('Verification of Supremum Criterion')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()