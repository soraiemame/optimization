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

def gd_step(F,nF,u_opt,Fu_opt,a,u0):
    u = u0
    errors = []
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
        u_next = u - a * nFuk
        u = u_next
    return np.array(errors)

def gd_back_track(F,nF,u_opt,Fu_opt,u0):
    u = u0
    errors = []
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

        u = u_next
    return np.array(errors)

def task2():
    u0 = np.array([3.0,-3.0,2.0])

    results = [
        (r"Fixed $\alpha = 1/L$", gd_step(F1, nF1, u1_opt, F1u1_opt, 1.0 / L, u0)),
        (r"Fixed $\alpha = 2/L$", gd_step(F1, nF1, u1_opt, F1u1_opt, 2.0 / L, u0)),
        (r"Fixed $\alpha = 3/L$", gd_step(F1, nF1, u1_opt, F1u1_opt, 3.0 / L, u0)),
        ("Backtracking", gd_back_track(F1, nF1, u1_opt, F1u1_opt, u0)),
    ]

    plt.figure(figsize=(8, 5))
    for label, errors in results:
        iters = np.arange(len(errors))
        # 丸め誤差で非正となった点は片対数表示から除外
        mask = errors > 0
        plt.semilogy(iters[mask], errors[mask], label=label)

    plt.xlabel("Iteration $k$")
    plt.ylabel(r"$F_1(u^{(k)}) - F_1(u_1^\star)$")
    plt.title(r"Convergence on $F_1$ ($u^{(0)} = (3, -3, 2)^\top$)")
    plt.grid(True, which="both", linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()
    plt.savefig("task2_F1.png", dpi=200)
    plt.show()

def task3():
    init_points = [
        (r"$(0, 0, 0)^\top$", np.array([0, 0, 0], dtype=float)),
        (r"$(3, -3, 2)^\top$", np.array([3, -3, 2], dtype=float)),
        (r"$(8, -8, 6)^\top$", np.array([8, -8, 6], dtype=float)),
    ]

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))

    for ax, (pt_label, u0) in zip(axes, init_points):
        print(f"=== u0 = {pt_label} ===")
        print("[Fixed alpha = 0.01]", end=" ")
        err_001 = gd_step(F2, nF2, u2_opt, F2u2_opt, 0.01, u0)

        print("[Fixed alpha = 0.05]", end=" ")
        err_005 = gd_step(F2, nF2, u2_opt, F2u2_opt, 0.05, u0)

        print("[Backtracking]", end=" ")
        err_bt = gd_back_track(F2, nF2, u2_opt, F2u2_opt, u0)

        results = [
            (r"Fixed $\alpha = 0.01$", err_001),
            (r"Fixed $\alpha = 0.05$", err_005),
            ("Backtracking", err_bt),
        ]

        for label, errors in results:
            iters = np.arange(len(errors))
            mask = errors > 0
            ax.semilogy(iters[mask], errors[mask], label=label)

        ax.set_title(f"$u^{{(0)}} = $ {pt_label}")
        ax.set_xlabel("Iteration $k$")
        ax.set_ylabel(r"$F_2(u^{(k)}) - F_2(u_2^\star)$")
        ax.grid(True, which="both", linestyle="--", alpha=0.6)
        ax.legend()

    plt.tight_layout()
    plt.savefig("task3_F2.png", dpi=200)
    plt.show()

task2()
task3()
