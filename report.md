# 最適化手法レポート

# 問題1

$f:\mathbb{R}^{d}\rightarrow\mathbb{R}$ を微分可能な関数とし，最急降下法

$$x^{(k+1)}=x^{(k)}-\alpha_{k}\nabla f(x^{(k)})$$

を考える．ノルムはユークリッドノルムとする．

## (1)
$f$ の勾配が $L>0$ に関して Lipschitz 連続，すなわち任意の $x,y\in\mathbb{R}^{d}$ に対し

$$\|\nabla f(x)-\nabla f(y)\|\le L\|x-y\|$$

を満たすとする．$f$ が凸で，最小解 $x^*$ が存在するとする．ステップ幅を $\alpha_{k}=1/L$ とした最急降下法について，任意の整数 $N\ge1$ に対して

$$f(x^{(N)})-f(x^{*})\le\frac{L\|x^{(0)}-x^{*}\|^{2}}{2N} \tag{1}$$

を証明せよ．ただし，微分可能な凸関数について成り立つ次の不等式は，証明せずに用いてよい．

$$f(z)\ge f(x)+\langle\nabla f(x),z-x\rangle \quad (x,z\in\mathbb{R}^{d}).$$


**解答**

勾配 $\nabla f$ が $L$-Lipschitz 連続（$L$-平滑）であることから，講義資料1の11pの式より，任意の $x, y \in \mathbb{R}^d$ に対して次が成り立つ．

$$f(y) \le f(x) + \langle \nabla f(x), y - x \rangle + \frac{L}{2}\Vert{}y - x\Vert{}^2$$

ここで $y = x^{(k+1)}$，$x = x^{(k)}$ とおくと，

$$f(x^{(k+1)}) \le f(x^{(k)}) + \langle \nabla f(x^{(k)}), x^{(k+1)} - x^{(k)} \rangle + \frac{L}{2}\Vert{}x^{(k+1)} - x^{(k)}\Vert{}^2$$

を得る．更新式 $x^{(k+1)} = x^{(k)} - \frac{1}{L}\nabla f(x^{(k)})$ より $x^{(k+1)} - x^{(k)} = -\frac{1}{L}\nabla f(x^{(k)})$ であるから，

$$\begin{aligned} f(x^{(k+1)}) &\le f(x^{(k)}) + \left\langle \nabla f(x^{(k)}), -\frac{1}{L}\nabla f(x^{(k)}) \right\rangle + \frac{L}{2}\left\Vert{}-\frac{1}{L}\nabla f(x^{(k)})\right\Vert{}^2 \\ &= f(x^{(k)}) - \frac{1}{L}\Vert{}\nabla f(x^{(k)})\Vert{}^2 + \frac{1}{2L}\Vert{}\nabla f(x^{(k)})\Vert{}^2 \\ &= f(x^{(k)}) - \frac{1}{2L}\Vert{}\nabla f(x^{(k)})\Vert{}^2 \qquad \cdots \text{(A)} \end{aligned}$$

となる．次に，問題文 にある通り $f$ の凸性より任意の $x, z \in \mathbb{R}^d$ に対して $f(z) \ge f(x) + \langle \nabla f(x), z - x \rangle$ が成り立つ．$z = x^*$，$x = x^{(k)}$ とおくと，

$$f(x^*) \ge f(x^{(k)}) + \langle \nabla f(x^{(k)}), x^* - x^{(k)} \rangle$$より，$$f(x^{(k)}) - f(x^*) \le \langle \nabla f(x^{(k)}), x^{(k)} - x^* \rangle$$

が成り立つ．   (A) とこの不等式を組み合わせると，各 $k \ge 0$ に対して
$$\begin{aligned} f(x^{(k+1)}) - f(x^*) &\le f(x^{(k)}) - f(x^*) - \frac{1}{2L}\Vert{}\nabla f(x^{(k)})\Vert{}^2 \\ &\le \langle \nabla f(x^{(k)}), x^{(k)} - x^* \rangle - \frac{1}{2L}\Vert{}\nabla f(x^{(k)})\Vert{}^2 
\\ &= \frac{L}{2}\left( 2\left\langle \frac{1}{L}\nabla f(x^{(k)}), x^{(k)} - x^* \right\rangle - \Vert{}\frac{1}{L}\nabla f(x^{(k)})\Vert{}^2 \right)
\\ &= \frac{L}{2}\left( \Vert x^{(k)} - x^* \Vert^2 - \left\Vert x^{(k)} - x^* - \frac{1}{L}\nabla f(x^{(k)}) \right\Vert^2 \right)
\\ &= \frac{L}{2}\left( \Vert{}x^{(k)} - x^*\Vert{}^2 - \Vert{}x^{(k+1)} - x^*\Vert{}^2 \right) \end{aligned}$$

を得る．   この不等式を $k = 0, 1, \dots, N-1$ について足し合わせると，右辺は望遠鏡和となって打ち消し合い，$\Vert{}x^{(N)} - x^*\Vert{}^2 \ge 0$ であることから，

$$\sum_{k=0}^{N-1} f(x^{(k+1)}) - N f(x^*) \le \frac{L}{2}\left(\Vert{}x^{(0)} - x^*\Vert{}^2 - \Vert{}x^{(N)} - x^*\Vert{}^2\right) \le \frac{L}{2}\Vert{}x^{(0)} - x^*\Vert{}^2$$

となる．(A) より $f(x^{(k+1)}) \le f(x^{(k)})$ なので $\{f(x^{(k)})\}$ は単調非増加である．したがって $k = 0, 1, \dots, N-1$ に対して $f(x^{(N)}) \le f(x^{(k+1)})$ が成り立つ．よって $\sum_{k=0}^{N-1} f(x^{(k+1)}) \ge N f(x^{(N)})$ であり，
$$N\bigl(f(x^{(N)}) - f(x^*)\bigr) \le \frac{L}{2}\Vert{}x^{(0)} - x^*\Vert{}^2$$
を得る．$N \ge 1$ で両辺を割ることで，求める不等式   $$f(x^{(N)}) - f(x^*) \le \frac{L\Vert{}x^{(0)} - x^*\Vert{}^2}{2N}$$が示された．

---

以下では1変数の関数 $h:\mathbb{R}\rightarrow\mathbb{R}$, $h(t)=t^{4}/4$ を考える．

## (2)

$h$ が凸であること，$h'$ が $\mathbb{R}$ 上で Lipschitz 連続ではないことを示せ．また，任意の $R>0$ に対して，区間 $[-R,R]$ 上での $h^{\prime}$ の Lipschitz 定数を1つ求めよ．

**解答**

$h(t) = \frac{t^4}{4}$ は $\mathbb{R}$ 上で2回微分可能であり，その1階微分・2階微分はそれぞれ$$h'(t) = t^3, \qquad h''(t) = 3t^2$$となる．すべての $t \in \mathbb{R}$ に対して $h''(t) = 3t^2 \ge 0$ が成り立つため，$h$ は $\mathbb{R}$ 上で凸関数である．

次に， $h'$ が $\mathbb{R}$ 上で Lipschitz 連続ではないことを証明する．背理法により示す．$h'$ が $\mathbb{R}$ 上で Lipschitz 連続であると仮定すると，ある定数 $L > 0$ が存在して，任意の $x, y \in \mathbb{R}$ に対して$$\vert{}h'(x) - h'(y)\vert{} \le L \vert{}x - y\vert{}$$すなわち$$\vert{}x^3 - y^3\vert{} \le L \vert{}x - y\vert{}$$が成り立つ．$x \neq y$ のとき，両辺を $\vert{}x - y\vert{} > 0$ で割ると，$$\vert{}x^2 + xy + y^2\vert{} \le L$$が得られる．ここで $y = 0$ とおくと，任意の $x \neq 0$ に対して $x^2 \le L$ が成り立たなければならないが，$x > \sqrt{L}$ となるように $x$ を十分大きくとるとこの不等式は成立せず矛盾する．したがって，$h'$ は $\mathbb{R}$ 上で Lipschitz 連続ではない．

最後に，区間 $[-R, R]$ 上で $h'$ がLipschitz 連続であることを示し，Lipschitz定数を求める．任意の $R > 0$ に対して，$L = 3R^2$ とおく．任意の $x, y \in [-R, R]$ について考える．$x = y$ のとき，$\vert{}h'(x) - h'(y)\vert{} = 0 \le L\vert{}x - y\vert{}$ が成り立つ．$x \neq y$ のとき，$\vert{}x\vert{} \le R$ かつ $\vert{}y\vert{} \le R$ であるから，三角不等式より$$\frac{\vert{}h'(x) - h'(y)\vert{}}{\vert{}x - y\vert{}} = \frac{\vert{}x^3 - y^3\vert{}}{\vert{}x - y\vert{}} = \vert{}x^2 + xy + y^2\vert{} \le \vert{}x\vert{}^2 + \vert{}x\vert{}\vert{}y\vert{} + \vert{}y\vert{}^2 \le R^2 + R^2 + R^2 = 3R^2 = L$$が成り立つ．よって $\vert{}h'(x) - h'(y)\vert{} \le 3R^2 \vert{}x - y\vert{}$ となる．以上より，任意の $x, y \in [-R, R]$ に対して $\vert{}h'(x) - h'(y)\vert{} \le 3R^2 \vert{}x - y\vert{}$ が成立するため，区間 $[-R, R]$ 上での $h'$ の Lipschitz 定数の1つは $L = 3R^2$ である．

## (3)

$h$ に対する固定ステップ幅 $\alpha>0$ の最急降下法

$$t^{(k+1)}=t^{(k)}-\alpha(t^{(k)})^{3}$$

を考え，$t^{(0)}\ne0$ とする．以下の各場合について $\{t^{(k)}\}$ が収束するか，周期的に振動するか，あるいは絶対値が発散するかを判定し，証明せよ．

* $0<\alpha(t^{(0)})^{2}<2$
* $\alpha(t^{(0)})^{2}=2$
* $\alpha(t^{(0)})^{2}>2$

**解答**

$h'(t) = t^3$ であるから，最急降下法の更新式は$$t^{(k+1)} = t^{(k)} - \alpha (t^{(k)})^3 = t^{(k)}\bigl(1 - \alpha (t^{(k)})^2\bigr)$$
となる．両辺の絶対値をとると，すべての $k \ge 0$ に対して
   $$\vert{}t^{(k+1)}\vert{} = \vert{}t^{(k)}\vert{}\,\bigl\vert{}1 - \alpha (t^{(k)})^2\bigr\vert{}$$
が成り立つ．$t^{(0)} \neq 0$ と $\alpha > 0$ に注意して，以下の3通りに場合分けする．

$0 < \alpha (t^{(0)})^2 < 2$ のとき（$0$ に収束）
$-1 < 1 - \alpha (t^{(0)})^2 < 1$ なので $\bigl\vert{}1 - \alpha (t^{(0)})^2\bigr\vert{} < 1$ となり，帰納的にすべての $k$ で $0 \le \alpha (t^{(k)})^2 < 2$ と $\bigl\vert{}1 - \alpha (t^{(k)})^2\bigr\vert{} \le 1$ が保たれる．よって $\{\vert{}t^{(k)}\vert{}\}$ は広義単調減少かつ $0$ 以上で下に有界なため，ある $c \ge 0$ に収束する．極限をとると $c = c\,\bigl\vert{}1 - \alpha c^2\bigr\vert{}$ となるが，$c > 0$ とすると $0 < \alpha c^2 < 2$ より $\bigl\vert{}1 - \alpha c^2\bigr\vert{} < 1$ となって矛盾するため $c = 0$．したがって $t^{(k)} \to 0$．

$\alpha (t^{(0)})^2 = 2$ のとき（周期的に振動）
$t^{(1)} = t^{(0)}(1 - 2) = -t^{(0)}$ であり，$(t^{(1)})^2 = (t^{(0)})^2$ なので $\alpha (t^{(1)})^2 = 2$ が続く．同様に $t^{(2)} = -t^{(1)} = t^{(0)}$ となり，$t^{(0)}$ と $-t^{(0)}$ を周期 2 で振動する．

$\alpha (t^{(0)})^2 > 2$ のとき（絶対値が発散）
$r = \alpha (t^{(0)})^2 - 1 > 1$ とおくと，$\bigl\vert{}1 - \alpha (t^{(0)})^2\bigr\vert{} = r$ であり，$\vert{}t^{(k)}\vert{}$ が単調増加することで $\alpha (t^{(k)})^2$ も単調増加する．したがってすべての $k$ で $\bigl\vert{}1 - \alpha (t^{(k)})^2\bigr\vert{} = \alpha (t^{(k)})^2 - 1 \ge r$ が成り立ち，$\vert{}t^{(k)}\vert{} \ge r^k \vert{}t^{(0)}\vert{}$ を得る．$r > 1$ なので $k \to \infty$ で $\vert{}t^{(k)}\vert{} \to \infty$． 

## (4)

$0<\alpha(t^{(0)})^{2}<1$ と仮定する．

(i) $s_{k}=1/(t^{(k)})^{2}$ とおく．$s_{k+1}$ を $s_{k}$ で表せ．

**解答**

最急降下法の更新式 $t^{(k+1)} = t^{(k)} - \alpha (t^{(k)})^3$ の右辺を $t^{(k)}$ でくくり，両辺を二乗すると $$(t^{(k+1)})^2 = (t^{(k)})^2 \left(1 - \alpha (t^{(k)})^2\right)^2$$ が得られる．ここで $0 < \alpha (t^{(k)})^2 < 1$ ならば $0 < 1 - \alpha (t^{(k)})^2 < 1$ なので，$\alpha (t^{(k+1)})^2 = \alpha (t^{(k)})^2 (1 - \alpha (t^{(k)})^2)^2 \in (0, 1)$ となる．よって，仮定 $0 < \alpha (t^{(0)})^2 < 1$ と更新式により，数学的帰納法によってすべての $k \ge 0$ に対して $0 < \alpha (t^{(k)})^2 < 1$ ，特に $t^{(k)} \neq 0$ かつ $1 - \alpha (t^{(k)})^2 > 0$ が成り立つ．したがって，両辺の逆数をとることができ，$s_k = \frac{1}{(t^{(k)})^2}$ すなわち $(t^{(k)})^2 = \frac{1}{s_k}$ を代入することで，$$\begin{aligned} s_{k+1} &= \frac{1}{(t^{(k+1)})^2} \\ &= \frac{1}{(t^{(k)})^2 \left(1 - \alpha (t^{(k)})^2\right)^2} \\ &= s_k \left(1 - \frac{\alpha}{s_k}\right)^{-2} \end{aligned}$$

と表せる．

(ii) $0<u<1$ に対して $(1-u)^{-2}\ge1+2u$ が成り立つことを示し，$s_{k+1}\ge s_{k}+2\alpha$ を導け．

**解答**

$0 < u < 1$ のとき $(1 - u)^2 > 0$ であるから，示すべき不等式 $(1 - u)^{-2} \ge 1 + 2u$ は，両辺に $(1 - u)^2$ を掛けた$$1 \ge (1 - u)^2 (1 + 2u)$$と同値である．そこで，関数 $\phi(u) = (1 - u)^2 (1 + 2u)$ を定義し微分すると，$$\phi'(u) = -6u(1 - u) $$となる．$0 < u < 1$ の範囲では $u > 0$ かつ $1 - u > 0$ であるから $\phi'(u) < 0$ となり，$\phi(u)$ は区間 $[0, 1)$ 上で狭義単調減少である．したがって，任意の $0 < u < 1$ に対して$$\phi(u) < \phi(0) = 1$$すなわち $(1 - u)^2 (1 + 2u) < 1$ が成り立つ．両辺を $(1 - u)^2 > 0$ で割ることで，
$$(1 - u)^{-2} \gt 1 + 2u$$
なので， $(1 - u)^{-2} \ge 1 + 2u$ が示された．

次に， $s_{k+1} \ge s_k + 2\alpha$ を導く．各 $k \ge 0$ に対して $u_k = \frac{\alpha}{s_k} = \alpha (t^{(k)})^2$ とおくと，(i) で確認したように $0 < u_k < 1$ が成り立つ．よって，上で示した不等式を $u = u_k$ に適用でき，$$\left(1 - \frac{\alpha}{s_k}\right)^{-2} \ge 1 + \frac{2\alpha}{s_k}$$ となる．$s_k = \frac{1}{(t^{(k)})^2} > 0$ であるから，(i) の漸化式の両辺に適用すると，$$\begin{aligned} s_{k+1} &= s_k \left(1 - \frac{\alpha}{s_k}\right)^{-2} \\ &\ge s_k \left(1 + \frac{2\alpha}{s_k}\right) \\ &= s_k + 2\alpha \end{aligned}$$
が導かれる．

(iii) 以上より，すべての $k\ge0$ に対して

$$h(t^{(k)})\le\frac{1}{4((t^{(0)})^{-2}+2\alpha k)^{2}}$$

が成立することを示せ．さらに，式 (1) と比較して，一般的な収束率の評価とこの関数に固有の収束率の評価との違いを述べよ．ただし，$h$ は大域的に $L$-平滑ではないことに注意せよ．

**解答**

(ii) で示した漸化式 $s_{k+1} \ge s_k + 2\alpha$ を $k$ 回繰り返し適用すると，すべての $k \ge 0$ に対して$$s_k \ge s_0 + 2\alpha k$$が成り立つ．ここで $s_0 = (t^{(0)})^{-2} > 0$ および $\alpha > 0$ より，右辺はすべての $k \ge 0$ で正（$s_0 + 2\alpha k > 0$）であり，$s_k > 0$ も保証される．したがって，両辺は正なので2乗して逆数をとると不等号の向きが反転し，$$\frac{1}{s_k^2} \le \frac{1}{(s_0 + 2\alpha k)^2}$$を得る．$s_k = (t^{(k)})^{-2}$ より $\frac{1}{s_k^2} = (t^{(k)})^4$ であり，$s_0 = (t^{(0)})^{-2}$ を代入して両辺を $4$ で割ることで，$$h(t^{(k)}) = \frac{(t^{(k)})^4}{4} \le \frac{1}{4\bigl((t^{(0)})^{-2} + 2\alpha k\bigr)^2}$$

が得られる．
収束率を評価する．一般の $L$-平滑凸関数に対する式 (1) の評価では $f(x^{(k)}) - f(x^*) = O(1/k)$ である． 一方， $h(t) = t^4/4$（最適値 $t^*=0,\ h(t^*)=0$）では $h(t^{(k)}) = O(1/k^2)$ となる．よって，漸近的にはより速いオーダーで収束することが分かる．
しかし， $h$ は(2) で示した通り大域的に $L$ -平滑ではないため，式 (1) のような「任意に大きな初期値に対しても固定ステップ幅 $\alpha = 1/L$ で一様に収束する」という保証は成立しない．

実際， $h$ では初期値 $t^{(0)}$ に応じて $0 < \alpha(t^{(0)})^2 < 1$（収束条件としては $< 2$）を満たすようにステップ幅 $\alpha$ を十分小さく選ぶ必要があり，さらに原点の近くで曲率 $h''(t) = 3t^2$ が $0$ に近づくため，定数倍の観点では初期値が小さいほど（$s_0 = (t^{(0)})^{-2}$ が大きいほど）収束が遅くなる． 

---

## 問題2

以下の2種類の関数 $F_{1},F_{2}:\mathbb{R}^{3}\rightarrow\mathbb{R}$ を考える．

$$F_{1}(x,y,z)=\frac{1}{2}(x^{2}+2y^{2}+3z^{2})+\log(1+e^{x+2y-z})-2x+y-z, \tag{2}$$

$$F_{2}(x,y,z)=F_{1}(x,y,z)+\frac{1}{4}(x^{4}+y^{4}+z^{4}). \tag{3}$$

両者について，最小解は存在し，一意であることは証明せずに用いてよい．最小解をそれぞれ $u_{1}^{*},u_{2}^{*}$ とする．数値実験で参照する最適解と最適値として，次の数値を与える．

$$u_{1}^{*}\approx (1.634512511951, -0.865487488049, 0.455162496016)^\top, \quad F_{1}(u_{1}^{*})\approx -1.739133220829467,$$

$$u_{2}^{*}\approx (0.918550841665, -0.661623597562, 0.412142628048)^\top, \quad F_{2}(u_{2}^{*})\approx -1.197460526209659.$$

丸め誤差により計算した関数値差が非正となった点は，片対数表示から除外してよい．

数値実験では最急降下法

$$u^{(k+1)}=u^{(k)}-\alpha_{k}\nabla F_{j}(u^{(k)}) \quad (j=1,2)$$

を用いる．固定ステップ幅法と，Armijo 条件

$$F_{j}(u^{(k)}-\alpha\nabla F_{j}(u^{(k)}))\le F_{j}(u^{(k)})-c\alpha\|\nabla F_{j}(u^{(k)})\|^{2}$$

によるバックトラッキング法を比較する．バックトラッキング法の初期試行ステップ幅を $1$，縮小率を $\rho=0.5$，Armijo 定数を $c=0.25$ とする．すべての実験で，共通の停止条件

$$\|\nabla F_{j}(u^{(k)})\|\le10^{-7}$$

を用い，最大反復回数は550回とする．上記条件を満たした場合，または最大反復回数に達した場合に反復を終了する．ただし，発散による数値的なオーバーフロー等が起こる場合には途中で打ち切り，その理由と反復回数を報告してよい．

(1) $F_{1},F_{2}$ が凸であることを確認せよ．また，各関数の勾配を求めよ．さらに，$F_{1}$ の勾配が大域的に Lipschitz 連続であり，$L=9/2$ を Lipschitz 定数として利用できることを確認せよ．ただし，$s\in\mathbb{R}$ に対する $\varphi(s)=\log(1+e^{s})$ が $0\le\varphi^{\prime\prime}(s)\le1/4$ を満たすことは証明せずに用いてよい．一方，$F_{2}$ の勾配が大域的には Lipschitz 連続でないことを示せ．

**解答**

$F_1,\ F_2$ が凸であることを示す．$F_1, F_2$ はいずれも $C^2$ 級関数であるため，それぞれのヘッセ行列が任意の $u \in \mathbb{R}^3$ で半正定値であることを示す．$F_1$ のヘッセ行列 $\nabla^2 F_1(u)$ は，$a = (1,2,-1)^\top,\ s = a^\top u$ とすると， $F_1$ の対数関数の項が $\log(1+\exp(s))$ と表せるため
$$\nabla^2 F_1(u) = D_1 + \varphi''(s) a a^\top, \quad D_1 = \operatorname{diag}(1, 2, 3)$$
と表せる．
これが半正定値であることを示す．任意のベクトル $v = (v_1, v_2, v_3)^\top \in \mathbb{R}^3$ に対して， $0 \le \varphi''(s) \le \frac{1}{4}$ であるから，
$$v^\top \nabla^2 F_1(u) v = (v_1^2 + 2v_2^2 + 3v_3^2) + \varphi''(s)(a^\top v)^2 \ge v_1^2 + 2v_2^2 + 3v_3^2 \ge 0$$
が成り立つため，$\nabla^2 F_1(u) \succeq O$ であり，$F_1$ は凸である．

次に $F_2(u) = F_1(u) + \frac{1}{4}(x^4 + y^4 + z^4)$ のヘッセ行列は   $$\nabla^2 F_2(u) = \nabla^2 F_1(u) + \operatorname{diag}(3x^2, 3y^2, 3z^2)$$であり，足される対角行列が常に半正定値であるため， $\nabla^2 F_2(u)$ も半正定値であり，$F_2$ も凸である．
（これらの関数の凸性は凸関数やアフィン関数の合成からも示すことができる）

各関数の勾配は以下の通りである．
$$\nabla F_1(x, y, z) = \begin{pmatrix} x + \dfrac{1}{1 + e^{-(x+2y-z)}} - 2 \\ 2y + \dfrac{2}{1 + e^{-(x+2y-z)}} + 1 \\ 3z - \dfrac{1}{1 + e^{-(x+2y-z)}} - 1 \end{pmatrix}$$ $$\nabla F_2(x, y, z) = \nabla F_1(x, y, z) + \begin{pmatrix} x^3 \\ y^3 \\ z^3 \end{pmatrix} = \begin{pmatrix} x + x^3 + \dfrac{1}{1 + e^{-(x+2y-z)}} - 2 \\ 2y + y^3 + \dfrac{2}{1 + e^{-(x+2y-z)}} + 1 \\ 3z + z^3 - \dfrac{1}{1 + e^{-(x+2y-z)}} - 1 \end{pmatrix}$$

次に， $F_{1}$ の勾配が大域的に Lipschitz 連続であり，$L=9/2$ を Lipschitz 定数として利用できることを示す．2点 $u, w$ の勾配の差を評価する．

$$\nabla F_1(u) - \nabla F_1(w) = D_1(u - w) + \big(\varphi'(a^\top u) - \varphi'(a^\top w)\big) a$$

両辺のノルムを取り，三角不等式を使うことで

$$\Vert{}\nabla F_1(u) - \nabla F_1(w)\Vert{} \le \Vert{}D_1(u - w)\Vert{} + \big\vert{}\varphi'(a^\top u) - \varphi'(a^\top w)\big\vert{} \, \Vert{}a\Vert{}$$

ここで，

$$\Vert{}D_1(u - w)\Vert{} = \sqrt{(u_1-w_1)^2 + 4(u_2-w_2)^2 + 9(u_3-w_3)^2} \le \sqrt{9\Vert{}u - w\Vert{}^2} = 3\Vert{}u - w\Vert{}$$
$0 \le \varphi''(s) \le \frac{1}{4}$ と，平均値の定理により
$$\big\vert{}\varphi'(a^\top u) - \varphi'(a^\top w)\big\vert{} \le \frac{1}{4}\vert{}a^\top(u - w)\vert{} \le \frac{1}{4}\Vert{}a\Vert{}\,\Vert{}u - w\Vert{}$$

であるから，

$$\Vert{}\nabla F_1(u) - \nabla F_1(w)\Vert{} \le 3\Vert{}u - w\Vert{} + \frac{1}{4}\Vert{}a\Vert{}^2\,\Vert{}u - w\Vert{}$$

$\Vert{}a\Vert{}^2 = 6$ であるから， $$\Vert{}\nabla F_1(u) - \nabla F_1(w)\Vert{} \le \frac{9}{2}\Vert{}u - w\Vert{}$$

が任意の $u,w \in \mathbb{R}^3$ について成立することが分かる．よって， $F_1$ の勾配は大域的に Lipschitz 連続であり，Lipschitz 定数として $\frac{9}{2}$ が取れることが示された．

最後に， $F_2$ の勾配が大域的に Lipschitz 連続ではないことを示す．
背理法で示す．ある定数 $L > 0$ が存在して，任意の $u, w \in \mathbb{R}^3$ に対して
$$\Vert{}\nabla F_2(u) - \nabla F_2(w)\Vert{} \le L \Vert{}u - w\Vert{}$$
と仮定する． $u = (t, 0, 0)^\top$, $w = (0, 0, 0)^\top$ ($t > 0$) を代入すると，$\Vert{}u - w\Vert{} = t$ であり，勾配の第1成分の差のみに着目すると
$$\Vert{}\nabla F_2(u) - \nabla F_2(w)\Vert{} \ge \left\vert{} \left(t + t^3 + \varphi'(t) - 2\right) - \left(\varphi'(0) - 2\right) \right\vert{} = t + t^3 + \varphi'(t) - \varphi'(0)$$
となる．ここで， $t > 0$ で $\varphi'$ は単調増加なので $\varphi'(t) - \varphi'(0) > 0$ ．したがって，すべての $t > 0$ に対して
$$t + t^3 \le \Vert{}\nabla F_2(u) - \nabla F_2(w)\Vert{} \le L t \implies 1 + t^2 \le L$$
が成り立つ．しかし $t$ を十分大きくとると左辺が $L$ よりも大きくなってしまい矛盾する．ゆえに，$\nabla F_2$ は大域的に Lipschitz 連続では無い．

(2) $F_{1}$ に対し，固定ステップ幅 $\alpha=1/L$，$\alpha=2/L$，$\alpha=3/L$，およびバックトラッキング付き最急降下法を実装せよ．初期点を $u^{(0)}=(3,-3,2)^{\top}$ とし，反復回数に対する $F_{1}(u^{(k)})-F_{1}(u_{1}^{*})$ を片対数グラフに表示せよ．収束しない場合も含めて関数値の推移を確認し，片対数表示が困難な場合には通常の縦軸でも示してよい．結果を比較し，講義で導出した不等式

$$f(x^{(k+1)})\le f(x^{(k)})-\alpha\left(1-\frac{L\alpha}{2}\right)\|\nabla f(x^{(k)})\|^{2} \tag{4}$$

による降下保証と実際の挙動の関係を考察せよ．

**解答**

まず以下のようにライブラリのインポート， $F_1,F_2$ とそれらの勾配， $u_1^*,u_2^*$ やパラメータを記述した．

```py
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
```

この上で以下のようにアルゴリズムを実装した．

```py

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
```

`gd_step(F,nF,u_opt,Fu_opt,a,u0)` は固定ステップ，`gd_back_track(F,nF,u_opt,Fu_opt,u0)` はバックトラッキング付きの最急降下法を実行し，誤差を配列として返す．オーバーフローした場合や収束した場合はその時点でループを抜ける．

これらは自分で実装を行った．この後，(2)の問題設定を元に最急降下法を実行し，グラフにプロットを行うコードをAIの補助を受けながら作成した．

```py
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
```

`task2()` を実行すると以下のようなグラフが出力される．

![](2/task2_F1.png)
図1

グラフより，バックトラッキング付き， $\alpha = 2/L,1/L$ の順で収束が速く誤差は指数的に減っていっていることが分かる．そして， $\alpha = 3/L$ のときは誤差が初期値よりも増えていってしまい収束しないことが分かる．

次に以下の降下保証の(4)式に固定ステップ幅の数値を代入してみると以下のようになる．

$\alpha = 1/L$ のとき：$$f(x^{(k+1)}) \le f(x^{(k)}) - \frac{1}{2L}\Vert{}\nabla f(x^{(k)})\Vert{}^2$$
となり，1反復あたりの「保証される減少量」は最大である．
$\alpha = 2/L$ のとき：$$f(x^{(k+1)}) \le f(x^{(k)}) - 0 \cdot \Vert{}\nabla f(x^{(k)})\Vert{}^2 = f(x^{(k)})$$
減少量の保証はちょうど $0$ となる．つまり，悪化はしないが，減る保証もない．
$\alpha = 3/L$ のとき：$$f(x^{(k+1)}) \le f(x^{(k)}) + \frac{3}{2L}\Vert{}\nabla f(x^{(k)})\Vert{}^2$$
係数がマイナスになり，関数値が増加することを許してしまう．つまり，降下保証はされない．

上で述べた通り降下が保証されている量が一番大きいのは $\alpha=1/L$ のときであるが，それよりも $\alpha=2/L$ やバックトラッキング付きのときの方が収束は速い．これは，式(4)があくまで大域的な Lipschitz 定数 $L$ を用いた降下保証の式であり，実際には局所的に曲率が $L$ よりも小さくなるため， $\alpha=2/L$ の方が減少が大きいことがあるからである．また，バックトラッキング付きだと，場所による曲率に応じて $\alpha$ を決めることができるため，これが最速で収束する．

(3) $F_{2}$ に対し，固定ステップ幅 $\alpha=0.01$，$\alpha=0.05$ およびバックトラッキング付き最急降下法を実装せよ．初期点を

$$u^{(0)}=(0,0,0)^{\top}, \quad u^{(0)}=(3,-3,2)^{\top}, \quad u^{(0)}=(8,-8,6)^{\top}$$

と変え，目的関数値と最適値との差の推移を比較せよ．発散または数値的なオーバーフローが生じる場合は，計算を打ち切ってよい．

**解答**

(2)で用いたコードを使用して以下のようにグラフを描画するコードをAIの補助を受けながら作成した．(2)と同様に，横軸に試行回数を取り，縦軸に誤差の対数を取って片対数プロットを行っている．

```py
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
```

`task3()` を実行すると以下のような画像ができる．

![](2/task3_F2.png)
図2

初期値が $u^{(0)}=(8,-8,6)^{\top}$ で $\alpha=0.05$ のときに $k = 6$ で`float`の上限超過するオーバーフローが起こったため，途中で計算を打ち切りそれまでの誤差をプロットしている． $\nabla F_2$ の3次の項に大きな値が代入された結果起きてしまったと考えられる．他の8つのグラフは収束しており，グラフ上でほとんど直線状なので，指数的に収束している．いずれの場合もバックトラッキング付きが最も収束が速い．

(4) バックトラッキング法が採用したステップ幅 $\alpha_{k}$ の推移を，$F_{1},F_{2}$ それぞれについて表示せよ．(2), (3)の結果から，大域的な $L$-平滑性の有無，初期点の違い，ステップ幅の選択が最急降下法の挙動に与える影響を考察せよ．

**解答**

(2),(3)で用いたバックトラッキング付き最急降下法のコードを変更し， $\alpha$ の推移が分かるようにした．さらに，得られた $\alpha$ の値をプロットするコードをAIの補助を受けながら作成した．

```py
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
```

`task4()`を実行すると以下のような画像ができる．

![](2/task4_alphas.png)
図3

$F_1$ のときはステップ幅が普通の縦軸のプロットでも十分識別できるが， $F_2$ のときはステップ幅が普通の縦軸のプロットでは識別しづらかったため，対数を取っている．この結果と，(2),(3)の結果から，大域的な $L$ -平滑性の有無，初期点の違い，ステップ幅の選択が与える影響について考察する．

まず，大域的な$L$-平滑性の有無は「初期点によらず収束が保証される共通の固定ステップ幅」の有無に影響を与える．$F_1$ は， $L=9/2$ が Lipschitz 定数として取れたので， $\alpha \in (0,2/L)$ を取ることで，初期点によらず大域的に収束することが保証される．一方で， $F_2$ は大域的に$L$-平滑ではなく，原点から離れるほど曲率が大きくなり，どんなに小さくステップ幅を選んだとしても原点から十分遠い点を初期点とすることで誤差が発散してしまうリスクがある．

次に初期点の違いは$L$-平滑性が無い関数の収束性やバックトラッキングの初期挙動に影響を与える．先程述べたように， $F_2$ は原点から離れるほど曲率が大きくなるので，固定ステップ幅の場合はこの初期点の選び方によって収束性が変わる．実際，(3)では $\alpha=0.05$ の場合に初期点を $u^{(0)}=(8,-8,6)^{\top}$ とした時だけ発散している様子が観察された．また，初期点の違いはバックトラッキングの初めの方の $\alpha$ に影響を与える．原点から離れるほど
反復の初期段階（$k=0$ 付近）で採用されるステップ幅 $\alpha_k$ が小さくなっている様子が図3より観察される．

最後にステップ幅の選択についてである．(2)~(4)で見てきたように $F_1,F_2$ いずれの場合でも固定ステップ幅よりもバックトラッキング付きの方が収束が速かった．固定ステップ幅の方法では， $\alpha$ を小さくとりすぎてしまうと最適点の近くの緩やかな箇所に入った時に進みが遅くなり，逆に大きくとりすぎてしまうと振動や発散を起こしてしまうというジレンマがある．一方でバックトラッキング付きの方法では，毎回 $\alpha$ を決める必要があった一方で，初めの方は発散しないように $\alpha$ を小さくとり，最適点の近くに来てからは大きくすることで安定した収束と速さを両立することができている．

まとめると以下のようになる．

- $L$-平滑は大域的な降下保証に影響を与える
- $L$-平滑でないと初期値によって発散してしまうリスクがある
- バックトラッキング付きでは固定ステップ幅のジレンマを解決できる

---

## 問題3

パラメータ $b>0$ に対して，次の制約付き最適化問題を考える．

$$\begin{aligned}
\min_{(x,y)\in\mathbb{R}^{2}} \quad & f(x,y)=e^{x}+e^{y} \\
\text{subject to} \quad & x\ge0, \quad y\ge0, \quad x+2y\ge b.
\end{aligned} \tag{5}$$

制約を $g_{1}(x,y)=-x\le0$, $g_{2}(x,y)=-y\le0$, $g_{3}(x,y)=b-x-2y\le0$ と書く．制約が等号で成立する場合，その制約は有効であるという．

(1) 目的関数と実行可能領域が凸であることを示せ．

**解答**

目的関数 $f(x,y) = e^x + e^y$ は $\mathbb{R}^2$ 上で2階連続微分可能であり，その勾配ベクトルおよびヘッセ行列は
$$\nabla f(x,y) = \begin{pmatrix} e^x \\ e^y \end{pmatrix}, \qquad \nabla^2 f(x,y) = \begin{pmatrix} e^x & 0 \\ 0 & e^y \end{pmatrix} = \operatorname{diag}(e^x, e^y)$$
である．任意の $(x,y) \in \mathbb{R}^2$ に対して $e^x > 0$ かつ $e^y > 0$ であるため，$\nabla^2 f(x,y)$ は $\mathbb{R}^2$ 上のすべての点で正定値（特に半正定値）であるから，$f$ は $\mathbb{R}^2$ 上の凸関数である．

実行可能領域を
$$C = \{(x,y) \in \mathbb{R}^2 \mid x \ge 0,\ y \ge 0,\ x + 2y \ge b\}$$
とおく．任意の 2 点 $(x_1, y_1), (x_2, y_2) \in C$ および任意の実数 $\theta \in [0, 1]$ をとると，2 点を結ぶ線分上の点
$$\theta(x_1, y_1) + (1-\theta)(x_2, y_2) = \bigl(\theta x_1 + (1-\theta)x_2,\ \theta y_1 + (1-\theta)y_2\bigr)$$
について，$\theta \ge 0,\ 1-\theta \ge 0$ および $(x_1, y_1), (x_2, y_2) \in C$ より以下が成り立つ．
$$\begin{aligned} &\theta x_1 + (1-\theta)x_2 \ge \theta \cdot 0 + (1-\theta) \cdot 0 = 0, \\ &\theta y_1 + (1-\theta)y_2 \ge \theta \cdot 0 + (1-\theta) \cdot 0 = 0, \\ &\bigl(\theta x_1 + (1-\theta)x_2\bigr) + 2\bigl(\theta y_1 + (1-\theta)y_2\bigr) = \theta(x_1 + 2y_1) + (1-\theta)(x_2 + 2y_2) \ge \theta b + (1-\theta)b = b. \end{aligned}$$
よって，線分上の任意の点 $\theta(x_1, y_1) + (1-\theta)(x_2, y_2)$ も $C$ に属するため，実行可能領域 $C$ は凸集合である．

(2) この問題に対する KKT 条件を，目的関数と制約関数の勾配および非負の係数 $\lambda_{1},\lambda_{2},\lambda_{3}$ を用いて記述せよ．

**解答**

点 $(x^*, y^*) \in \mathbb{R}^2$ が問題 (5) の KKT 条件を満たすことは，ある実数 $\lambda_1, \lambda_2, \lambda_3$ が存在して以下の4条件をすべて満たすことである．実行可能条件: $(x^*, y^*) \in C$，すなわち
$$g_1(x^*, y^*) \le 0, \quad g_2(x^*, y^*) \le 0, \quad g_3(x^*, y^*) \le 0$$
停留条件:$$\nabla f(x^*, y^*) + \sum_{j=1}^{3} \lambda_j \nabla g_j(x^*, y^*) = \begin{pmatrix} 0 \\ 0 \end{pmatrix}$$
相補性条件:$$\lambda_j g_j(x^*, y^*) = 0 \quad (j = 1, 2, 3)$$
符号条件: $$\lambda_j \ge 0 \quad (j = 1, 2, 3)$$

ここで，各関数の勾配を計算し， $g_1, g_2, g_3$ の表式を代入すると，今回の問題の KKT 条件は非負の係数 $\lambda_1, \lambda_2, \lambda_3 \ge 0$ を用いて次のように記述される．


$$\begin{cases} e^{x^*} - \lambda_1 - \lambda_3 = 0, \\ e^{y^*} - \lambda_2 - 2\lambda_3 = 0, \\ -x^* \le 0,\quad -y^* \le 0,\quad b - x^* - 2y^* \le 0, \\ -\lambda_1 x^* = 0,\quad -\lambda_2 y^* = 0,\quad \lambda_3(b - x^* - 2y^*) = 0, \\ \lambda_1 \ge 0,\quad \lambda_2 \ge 0,\quad \lambda_3 \ge 0. \end{cases}$$

(3) $b=1$ と $b=3$ のそれぞれについて，KKT条件を満たす最適点と係数 $\lambda_{1},\lambda_{2},\lambda_{3}$ を求め，有効制約を挙げよ．なお，この問題ではKKT条件を満たす点が最適点であることを証明せずに用いてよい．

**解答**

$b=1$ のとき

$x,y > 0$ であるとすると，相補性条件より $\lambda_1 = \lambda_2 = 0$ となる．このとき， $e^x = \lambda_3,\ e^y = 2\lambda_3$ となり， $x=(1-2\ln2) / 3 < 0$ となってしまうので不適．よって $x,y$ の一方が $0$ となる．
$y = 0$ であるとすると $\lambda_2=1-2e<0$ となるが，これは符号条件に矛盾するため不適．よって， $x=0$ である．このとき， $(x,y,\lambda_1,\lambda_2,\lambda_3) = (0,\frac{1}{2},1-\frac{\sqrt e}{2},0,\frac{\sqrt e}{2})$ となり，これはKKT条件を満たしている．よってこれが最適点と係数 $(\lambda_1,\lambda_2,\lambda_3)$ を表している．有効制約は $g_1(x,y) = 0,\ g_3(x,y) = 0$ である．

$b=3$ のとき

$x = 0$ であるとすると， $\lambda_1 = 1-\frac{\exp(3/2)}{2}<0$ となり，符号条件を満たさないため不適． $y = 0$ であるとすると， $\lambda_2 = 1 - 2e^3 < 0$ となり，これも符号条件を満たさない．よって $x,y > 0$ である．実際このとき $(x,y,\lambda_1,\lambda_2,\lambda_3) = (1-\frac{2}{3}\ln2,1+\frac{1}{3}\ln2,0,0,2^{-2/3}e)$ であり，これはKKT条件を満たしている．よってこれが最適点と係数 $(\lambda_1,\lambda_2,\lambda_3)$ を表している．有効制約は $g_3(x,y) = 0$ である．

(4) $b=1$ および $b=3$ のそれぞれについて，実行可能領域，目的関数の等高線，最適点，最適点における負の勾配ベクトル $-\nabla f(x^{*},y^{*})$，および有効制約の外向き法線ベクトル $\nabla g_{i}(x^{*},y^{*})$ を同一の座標平面上に図示せよ．

**解答**

それぞれの場合の最適点，最適点における負の勾配ベクトル，有効制約の外向き法線ベクトルを求める．

$b = 1$ のとき，最適点は $(0,1/2)$ であり，負の勾配ベクトルは $-\nabla f(x^{*},y^{*}) = -(1,\sqrt e)^\top$ ，有効制約の外向き法線ベクトルは， $g_1,g_3$ それぞれ $(-1,0),(-1,-2)$ である．

$b = 3$ のとき，最適点は $(1-\frac{2}{3}\ln2,1+\frac{1}{3}\ln2)$ であり，負の勾配ベクトルは $-\nabla f(x^{*},y^{*}) = -(e\ 2^{-2/3},e\ 2^{1/3})^\top$ ，有効制約の外向き法線ベクトルは， $g_3$ の $(-1,-2)$ である．これらの情報を元に図示を行うと以下のようになる．

![](3/problem3_kkt_geometry.png)
図4

なお，有効制約が切り替わる境界は $b = 2\ln 2 \approx 1.386$ である．これよりも $b$ が小さいと $g_1,g_3$ が有効制約となり，これよりも $b$ が大きいと $\lambda_1 = 0$ となり，有効制約は $g_3$ のみとなる． $b = 2\ln 2$ のときは有効制約は $g_1,g_3$ である．

最適点を $u^{*}=(x^{*},y^{*})^{\top}$，実行可能領域を $C$ とする．方向 $d=(d_{x},d_{y})^{\top}\in\mathbb{R}^{2}$ が最適点における実行可能方向であるとは，ある $\delta>0$ が存在して，任意の $0<\epsilon<\delta$ に対し $u^{*}+\epsilon d\in C$ が成立することをいう．各 $b$ について，次の問いに答えよ．

(i) 実行可能方向 $d$ が満たす必要十分条件を，$d_{x},d_{y}$ を用いて求めよ．

**解答**

直感的には最適点から少し進んでも実行可能領域内にいるためには，どの方向に進めばよいか，が実行可能方向である．いずれも(4)のグラフを見ることで分かる．
非有効制約 $g_i(u^*) < 0$ に関しては連続性により，十分小さい  $\epsilon \gt 0$ を取れば常に満たされる．そのため，有効制約について考えることで実行可能方向の満たすべき必要十分条件が分かる．

$b=1$ のとき，有効制約は $x \ge 0,\ x + 2y - 1 \ge 0$ であるので， $d_x \ge 0,\ d_x + 2d_y \ge 0$ が必要十分条件．
$b=3$ のとき，有効制約は $x + 2y - 3 \ge 0$ のみであるので， $d_x + 2d_y \ge 0$ が必要十分条件．

(ii) 任意の実行可能方向 $d$ に対して $\nabla f(u^{*})^{\top}d\ge0$ が成り立つことを示せ．さらに，実行可能領域内に $u^{*}$ より目的関数値の小さい点が存在しないことを説明せよ．

**解答**

任意の実行可能方向 $d$ に対して $\nabla f(u^{*})^{\top}d\ge0$ を示す．

有効制約の添字集合を $I(u^*) = \{i \in \{1,2,3\} \mid g_i(u^*) = 0\}$ とすると，相補性条件より $i \notin I(u^*)$ に対して $\lambda_i = 0$ であるから，停留条件より
$$\nabla f(u^*) = -\sum_{i \in I(u^*)} \lambda_i \nabla g_i(u^*)$$
が成り立つ．一方，任意の実行可能方向 $d$ と $i \in I(u^*)$ に対して，$g_i$ が一次関数であることと $g_i(u^*) = 0$ より，十分小さな $\epsilon > 0$ に対して
$$0 \ge g_i(u^* + \epsilon d) = g_i(u^*) + \epsilon \nabla g_i(u^*)^\top d = \epsilon \nabla g_i(u^*)^\top d$$
となり，$\nabla g_i(u^*)^\top d \le 0$ が成り立つ．符号条件 $\lambda_i \ge 0$ と合わせると，
$$\nabla f(u^*)^\top d = -\sum_{i \in I(u^*)} \lambda_i \bigl(\nabla g_i(u^*)^\top d\bigr) \ge 0$$
を得る．以下で $b = 1,3$ の場合に式を満たすことを検証する．

$b = 1$ のとき， 
$$\nabla f(u^*)^\top d = d_x + \sqrt{e}\,d_y = \underbrace{\left(1 - \frac{\sqrt{e}}{2}\right)}_{> 0} d_x + \underbrace{\frac{\sqrt{e}}{2}}_{> 0} (d_x + 2d_y)$$
実行可能方向 $d$ は $d_x \ge 0,\ d_x + 2d_y \ge 0$ を満たすので， $\nabla f(u^*)^\top d \ge 0$

$b = 3$ のとき，
$$\nabla f(u^*) = \left(e\,2^{-2/3},\, e\,2^{1/3}\right)^\top = e\,2^{-2/3}(1, 2)^\top$$
なので，
$$\nabla f(u^*)^\top d = e\,2^{-2/3}(d_x + 2d_y)$$
実行可能方向 $d$ は $d_x + 2d_y \ge 0$ を満たすので， $\nabla f(u^*)^\top d \ge 0$

したがっていずれの場合でも $\nabla f(u^{*})^{\top}d\ge0$ が示された．

次に，実行可能領域内に $u^{*}$ より目的関数値の小さい点が存在しないことを示す． $u \in C$ を任意に取る． $d = u - u^*$ とすると $C$ が凸であるため， $d$ は実行可能方向となる． よって， $\nabla f(u^*)^\top d \ge 0$ すなわち $\nabla f(u^*)^\top (u - u^*) \ge 0$ である．今， $f$ は凸関数であるから，

$$f(u) \ge f(u^*) + \nabla f(u^*)^\top (u - u^*)$$

であるから， $f(u) \ge f(u^*)$ である． $u \in C$ は任意であるから，実行可能領域内に $u^{*}$ より目的関数値の小さい点が存在しないことが示された．

(iii) 負の勾配 $-\nabla f(u^{*})$ と有効制約の外向き法線の関係を説明し，$b=1$ と $b=3$ でその関係がどう異なるか説明せよ．

**解答**

KKT 条件の停留条件より，負の勾配 $-\nabla f(u^*)$ は有効制約の外向き法線ベクトル $\{\nabla g_i(u^*)\}_{i \in I(u^*)}$ の非負線形結合として表される．（$I$ は有効制約となる制約のインデックスの集合）非負線形結合の各係数は(3)で求めた $\lambda_i$ である．実行可能方向 $d$ はすべての有効制約の外向き法線と $90^\circ$ 以上の角をなす方向である．これによって，どの実行可能方向 $d$ へ動いても目的関数を減少させられないことが保証されている．
$b = 1$: 有効制約は $g_1, g_3$ の2つである．したがって $-\nabla f(u^*)$ は，一次独立な2本の外向き法線 $\nabla g_1, \nabla g_3$ が張る2次元の凸錐の内部（2本の矢印の間）に位置している（$\lambda_1 > 0, \lambda_3 > 0$）．
$b = 3$: 有効制約は $g_3$ のみ．したがって $-\nabla f(u^*)$ は，単一の外向き法線 $\nabla g_3$ が生成する半直線上にあり，向きが完全に一致する（$\lambda_3 > 0$）．

# 計算環境

- OS:Windows11
- CPU:AMD Ryzen5 8645HS w/ Radeon760M Graphics
- メモリ容量:16GB
- Python 3.14.7

使用したライブラリなどのバージョン
- NumPy: 2.5.3
- Matplotlib: 3.11.2

# 使用したプログラムコード全体

使用したプログラムコードは各設問の解答欄に分割して掲載したほか，GitHub リポジトリ(https://github.com/soraiemame/numerical_analysis)にも公開している．
