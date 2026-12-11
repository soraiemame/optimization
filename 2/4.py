import numpy as np
import matplotlib.pyplot as plt

def F1(u):
    x,y,z = u
    res = 0
    res += (x * x + 2 * y * y + 3 * z * z) / 2.0
    res += np.logaddexp(0.0,x + 2 * y - z)
    # res += np.log(1 + np.exp(x + 2 * y - z))
    res += -2 * x + y - z
    return res

def F2(u):
    x,y,z = u
    res = F1(u)
    res += (x ** 4 + y ** 4 + z ** 4) / 4.0
    return res

# nabla
def nF1(u):
    x,y,z = u
    s = x + 2 * y - z
    if s > 0:
        e = 1.0 / (1.0 + np.exp(-s))
    else:
        e = np.exp(s) / (np.exp(s) + 1.0)
    return np.array([x + e - 2,2 * y + 2 * e + 1,3 * z - e - 1])

#nabla
def nF2(u):
    return nF1(u) + u ** 3

u1_opt = np.array([1.634512511951,-0.865487488049,0.455162496016])
u2_opt = np.array([0.918550841665,-0.661623597562,0.412142628048])

F1u1_opt = -1.739133220829467
F2u2_opt = -1.197460526209659

MAX_ITER = 550
c = 0.25
rho = 0.5
eps = 1e-7
a0 = 1.0
L = 9.0 / 2.0

def gd_back_track(F,nF,u_opt,Fu_opt,u0):
    u = u0
    errors = []
    als = []
    for k in range(MAX_ITER):
        nFuk = nF(u)
        Fu = F(u)
        nFuk_norm = np.linalg.norm(nFuk)
        if not np.isfinite(nFuk_norm) or not np.isfinite(Fu):
            print(f"Overflow: k = {k}")
            break
        if nFuk_norm <= eps:
            break
        e = Fu - Fu_opt
        errors.append(e)

        # Armijo
        a = a0
        u_next = u - a * nFuk
        nFuk_norm2 = np.sum(nFuk ** 2)
        while not (F(u_next) <= Fu - c * a * nFuk_norm2):
            a *= rho
            u_next = u - a * nFuk
        als.append(a)
        u = u_next
    return np.array(errors), np.array(als)

def task4():
    # 1. F1 に対するステップ幅の推移
    u0_f1 = np.array([3, -3, 2], dtype=float)
    print("=== F1: u0 = (3, -3, 2)^T ===")
    _, alphas_f1 = gd_back_track(F1, nF1, u1_opt, F1u1_opt, u0_f1)
    print("alpha_k:", alphas_f1)

    # 2. F2 に対するステップ幅の推移（3つの初期点）
    init_points_f2 = [
        (r"$(0, 0, 0)^\top$", np.array([0, 0, 0], dtype=float)),
        (r"$(3, -3, 2)^\top$", np.array([3, -3, 2], dtype=float)),
        (r"$(8, -8, 6)^\top$", np.array([8, -8, 6], dtype=float)),
    ]
    alphas_f2_dict = {}
    for pt_label, u0 in init_points_f2:
        print(f"=== F2: u0 = {pt_label} ===")
        _, alphas_f2 = gd_back_track(F2, nF2, u2_opt, F2u2_opt, u0)
        print("alpha_k:", alphas_f2)
        alphas_f2_dict[pt_label] = alphas_f2

    # 3. グラフ表示（左: F1, 右: F2）
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

    # F1 のプロット
    axes[0].plot(np.arange(len(alphas_f1)), alphas_f1, marker="o")
    axes[0].set_title(r"Step Size $\alpha_k$ on $F_1$ ($u^{(0)} = (3, -3, 2)^\top$)")
    axes[0].set_xlabel("Iteration $k$")
    axes[0].set_ylabel(r"Step size $\alpha_k$")
    axes[0].set_ylim(0, 1.1)
    axes[0].grid(True, linestyle="--", alpha=0.6)

    # F2 のプロット（2^(-6) から 2^(-1) まで変化するため底2の対数軸にすると見やすい）
    for pt_label, alphas in alphas_f2_dict.items():
        axes[1].plot(np.arange(len(alphas)), alphas, marker="o", label=f"$u^{{(0)}} = $ {pt_label}")
    axes[1].set_title(r"Step Size $\alpha_k$ on $F_2$")
    axes[1].set_xlabel("Iteration $k$")
    axes[1].set_ylabel(r"Step size $\alpha_k$")
    axes[1].set_yscale("log", base=2)
    axes[1].grid(True, which="both", linestyle="--", alpha=0.6)
    axes[1].legend()

    plt.tight_layout()
    plt.savefig("task4_alphas.png", dpi=200)
    plt.show()
task4()