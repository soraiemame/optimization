# $b = 1$ の時、最適点は $(0,1/2)$ であり、負の勾配ベクトルは $-\nabla f(x^{*},y^{*}) = -(1,\sqrt e)^\top$ 、有効制約の外向き法線ベクトルは、 $g_1,g_3$ それぞれ $(-1,0),(-1,-2)$
# $b = 3$ の時、最適点は $(1-\frac{2}{3}\ln2,1+\frac{1}{3}\ln2)$ であり、負の勾配ベクトルは $-\nabla f(x^{*},y^{*}) = -(e\ 2^{-2/3},e\ 2^{1/3})^\top$ 、有効制約の外向き法線ベクトルは、 $g_3$ の $(-1,-2)$ である。
# この情報を元に、$b=1$ および $b=3$ のそれぞれについて、実行可能領域、目的関数の等高線、最適点、最適点における負の勾配ベクトル $-\nabla f(x^{*},y^{*})$、および有効制約の外向き法線ベクトル $\nabla g_{i}(x^{*},y^{*})$ を同一の座標平面上に図示してくれるコードを書いて。

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# 2つのbに対する設定
cases = [
    {
        "b": 1,
        "u_star": np.array([0.0, 0.5]),
        "neg_grad": -np.array([1.0, np.sqrt(np.e)]),
        "normals": [
            (np.array([-1.0, 0.0]), r"$\nabla g_1(u^*) = (-1, 0)^\top$", "#2ca02c"),
            (np.array([-1.0, -2.0]), r"$\nabla g_3(u^*) = (-1, -2)^\top$", "#9467bd"),
        ],
        "xlim": (-2.2, 3.0),
        "ylim": (-2.5, 2.7),
    },
    {
        "b": 3,
        "u_star": np.array([1.0 - (2.0 / 3.0) * np.log(2.0), 1.0 + (1.0 / 3.0) * np.log(2.0)]),
        "neg_grad": -np.array([np.e * (2.0 ** (-2.0 / 3.0)), np.e * (2.0 ** (1.0 / 3.0))]),
        "normals": [
            (np.array([-1.0, -2.0]), r"$\nabla g_3(u^*) = (-1, -2)^\top$", "#9467bd"),
        ],
        "xlim": (-2.2, 4.2),
        "ylim": (-2.5, 3.9),
    },
]

fig, axes = plt.subplots(1, 2, figsize=(13, 6))

for ax, cfg in zip(axes, cases):
    b = cfg["b"]
    u = cfg["u_star"]
    neg_grad = cfg["neg_grad"]
    xlim, ylim = cfg["xlim"], cfg["ylim"]

    # メッシュグリッドの作成
    x = np.linspace(xlim[0], xlim[1], 500)
    y = np.linspace(ylim[0], ylim[1], 500)
    X, Y = np.meshgrid(x, y)
    Z = np.exp(X) + np.exp(Y)

    # 1. 実行可能領域 C の塗りつぶし
    feasible = (X >= 0) & (Y >= 0) & (X + 2 * Y >= b)
    ax.contourf(X, Y, feasible.astype(int), levels=[0.5, 1.5], colors=["#cfe2f3"], alpha=0.75)

    # 制約境界線の描画
    ax.axvline(0, color="dimgray", linestyle="--", linewidth=1.0)
    ax.axhline(0, color="dimgray", linestyle="--", linewidth=1.0)
    ax.plot(x, (b - x) / 2.0, color="#1f77b4", linewidth=1.6, label=rf"$x + 2y = {b}$")

    # 2. 目的関数の等高線
    f_opt = np.exp(u[0]) + np.exp(u[1])
    base_levels = np.linspace(1.5, 16.0, 12)
    cs = ax.contour(X, Y, Z, levels=base_levels, colors="peru", alpha=0.55, linewidths=0.9)
    ax.clabel(cs, inline=True, fontsize=7.5, fmt="%.1f")

    # 最適値を通る等高線を太線で強調
    cs_opt = ax.contour(X, Y, Z, levels=[f_opt], colors=["#d95f02"], linewidths=2.0)
    ax.clabel(cs_opt, inline=True, fontsize=8.5, fmt=rf"$f^*={f_opt:.2f}$")

    # 3. 最適点 u*
    ax.scatter(u[0], u[1], color="black", s=45, zorder=6, label=rf"$u^* = ({u[0]:.2f}, {u[1]:.2f})^\top$")

    # 4. 負の勾配ベクトル -∇f(u*)
    ax.quiver(
        u[0], u[1], neg_grad[0], neg_grad[1],
        angles="xy", scale_units="xy", scale=1,
        color="#d62728", width=0.008, zorder=7,
        label=r"$-\nabla f(u^*)$"
    )

    # 5. 有効制約の外向き法線ベクトル ∇g_i(u*)
    for n_vec, label, color in cfg["normals"]:
        ax.quiver(
            u[0], u[1], n_vec[0], n_vec[1],
            angles="xy", scale_units="xy", scale=1,
            color=color, width=0.008, zorder=7,
            label=label
        )

    # 凡例に実行可能領域を追加
    handles, labels = ax.get_legend_handles_labels()
    handles.insert(0, Patch(facecolor="#cfe2f3", alpha=0.75, label=r"Feasible region $C$"))

    ax.set_xlim(xlim)
    ax.set_ylim(ylim)
    ax.set_aspect("equal", adjustable="box")  # 法線の直交性を保つため等倍に設定
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.set_xlabel("$x$", fontsize=11)
    ax.set_ylabel("$y$", fontsize=11)
    ax.set_title(rf"$b = {b}$", fontsize=13)
    ax.legend(handles=handles, loc="upper right", fontsize=8.5, framealpha=0.92)

plt.tight_layout()
plt.savefig("problem3_kkt_geometry.png", dpi=300, bbox_inches="tight")
plt.show()