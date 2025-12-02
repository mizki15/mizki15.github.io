import math
import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.ticker import MaxNLocator  # ← 追加

# 日本語フォント設定（環境によって変更してください）
rcParams['font.family'] = 'MS Mincho'  # Windowsなら 'Yu Gothic' などでも可
rcParams['font.size'] = 12

# 最大項数
N = 20
pi_true = math.pi


def double_factorial(n):
    _ = 1
    for k in range(n, 0, -2):
        _ *= k
    return _
print(double_factorial(7))  # 確認用

# 本研究の級数
S_custom = []
s = 0
for n in range(N+1):
    term = math.factorial(n)/(double_factorial(2*n + 1))
    s += term
    print(abs(2*s - pi_true))
    S_custom.append(abs(2*s - pi_true))

# ライプニッツ級数
S_leib = []
s = 0
for n in range(N+1):
    s += (-1)**n / (2*n+1)
    S_leib.append(abs(4*s - pi_true))
    print(abs(4*s - pi_true))

# グラフ描画
plt.figure(figsize=(8,5))
plt.plot(range(N+1), S_custom, marker='', color='black', linestyle='-', label='本研究の級数')
plt.plot(range(N+1), S_leib, marker='', color='black', linestyle='--', label='ライプニッツ級数')
plt.xlim(0, N)
plt.ylim(0,2)
plt.xlabel('項数 $n$')
plt.ylabel(r'$|S_n - \pi|$')
plt.legend()
plt.gca().xaxis.set_major_locator(MaxNLocator(integer=True))

plt.tight_layout()
plt.show()
