import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np


mpl.rcParams["font.family"] = "DejaVu Serif"
mpl.rcParams["mathtext.fontset"] = "stix"
mpl.rcParams["font.size"] = 12

A = 1
OUTPUT_FILE = "variant29_tasks_3_4.png"


def create_task_3_data(a: float) -> tuple[np.ndarray, np.ndarray]:
    t = np.linspace(0, 1, 800)
    x = 6 * a * t**5
    y = 5 * a * t * (1 - t**8)
    return x, y


def create_task_4_data(a: float) -> tuple[np.ndarray, np.ndarray]:
    t = np.linspace(0, np.sqrt(3), 800)
    x = a * t**2
    y = (a / 3) * t * (3 - t**2)
    return x, y


def build_figure(a: float) -> plt.Figure:
    x3, y3 = create_task_3_data(a)
    x4, y4 = create_task_4_data(a)

    fig = plt.figure(figsize=(16, 10), facecolor="white")
    outer = fig.add_gridspec(
        1,
        2,
        width_ratios=[1, 1],
        left=0.04,
        right=0.98,
        top=0.95,
        bottom=0.05,
        wspace=0.12,
    )

    left = outer[0].subgridspec(3, 1, height_ratios=[0.14, 0.33, 0.53], hspace=0.18)
    ax3_title = fig.add_subplot(left[0])
    ax3_plot = fig.add_subplot(left[1])
    ax3_text = fig.add_subplot(left[2])

    ax3_title.axis("off")
    ax3_text.axis("off")

    title3 = (
        "№3. Найти длину дуги кривой, заданной параметрически\n"
        r"$x = 6a \cdot t^5,\quad y = 5a \cdot t(1-t^8),$" "\n"
        r"от точки $A(0;0)$ до точки $B(6a;0)$"
    )
    ax3_title.text(0.0, 0.95, title3, fontsize=16, va="top")

    ax3_plot.plot(x3, y3, linewidth=2, label=r"$x=6at^5,\ y=5at(1-t^8),\ a=1$")
    ax3_plot.scatter([0, 6 * a], [0, 0], s=35)
    ax3_plot.annotate("A(0,0)", (0, 0), xytext=(8, 8), textcoords="offset points", fontsize=10)
    ax3_plot.annotate("B(6a,0)", (6 * a, 0), xytext=(-48, 10), textcoords="offset points", fontsize=10)
    ax3_plot.set_title("График к №3", fontsize=13)
    ax3_plot.set_xlabel("x")
    ax3_plot.set_ylabel("y")
    ax3_plot.grid(True, alpha=0.3)
    ax3_plot.legend(loc="upper left", fontsize=9)

    text3 = (
        r"Найдём пределы параметра:" "\n"
        r"для точки $A(0;0)$: $x=6at^5=0 \Rightarrow t=0,$" "\n"
        r"для точки $B(6a;0)$: $x=6at^5=6a \Rightarrow t=1$" "\n\n"
        r"Используем формулу длины дуги:" "\n"
        r"$L=\int_{0}^{1}\sqrt{\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2}\,dt$" "\n\n"
        r"Найдём производные:" "\n"
        r"$\frac{dx}{dt}=30at^4,$" "\n"
        r"$y=5at(1-t^8)=5at-5at^9,$" "\n"
        r"$\frac{dy}{dt}=5a-45at^8=5a(1-9t^8)$" "\n\n"
        r"Тогда" "\n"
        r"$L=\int_0^1 \sqrt{(30at^4)^2+\left(5a(1-9t^8)\right)^2}\,dt$" "\n"
        r"$=5a\int_0^1 \sqrt{36t^8+(1-9t^8)^2}\,dt$" "\n\n"
        r"Раскроем скобки:" "\n"
        r"$(1-9t^8)^2=1-18t^8+81t^{16},$" "\n"
        r"$36t^8+(1-9t^8)^2=1+18t^8+81t^{16}=(1+9t^8)^2$" "\n\n"
        r"Следовательно," "\n"
        r"$L=5a\int_0^1 (1+9t^8)\,dt$" "\n"
        r"$=5a\left[t+t^9\right]_0^1$" "\n"
        r"$=5a((1+1)-(0+0))=10a$" "\n\n"
        r"$\mathbf{Ответ:}\ L=10a$"
    )
    ax3_text.text(0.0, 1.0, text3, fontsize=13, va="top")

    right = outer[1].subgridspec(3, 1, height_ratios=[0.16, 0.31, 0.53], hspace=0.18)
    ax4_title = fig.add_subplot(right[0])
    ax4_plot = fig.add_subplot(right[1])
    ax4_text = fig.add_subplot(right[2])

    ax4_title.axis("off")
    ax4_text.axis("off")

    title4 = (
        "№4. Найти площадь поверхности тела, образованного вращением дуги $AB$\n"
        "кривой, заданной параметрически\n"
        r"$x = a \cdot t^2,\quad y = \frac{1}{3}at(3-t^2),\quad A(0;0),\ B(3a;0),$" "\n"
        r"вокруг оси $OX$"
    )
    ax4_title.text(0.0, 0.95, title4, fontsize=16, va="top")

    ax4_plot.plot(x4, y4, linewidth=2, label=r"$x=at^2,\ y=\frac{1}{3}at(3-t^2),\ a=1$")
    ax4_plot.scatter([0, 3 * a], [0, 0], s=35)
    ax4_plot.annotate("A(0,0)", (0, 0), xytext=(8, 8), textcoords="offset points", fontsize=10)
    ax4_plot.annotate("B(3a,0)", (3 * a, 0), xytext=(-48, 10), textcoords="offset points", fontsize=10)
    ax4_plot.set_title("График к №4", fontsize=13)
    ax4_plot.set_xlabel("x")
    ax4_plot.set_ylabel("y")
    ax4_plot.grid(True, alpha=0.3)
    ax4_plot.legend(loc="upper left", fontsize=9)

    text4 = (
        r"Найдём пределы параметра:" "\n"
        r"для точки $A(0;0)$: $x=at^2=0 \Rightarrow t=0,$" "\n"
        r"для точки $B(3a;0)$: $x=at^2=3a \Rightarrow t=\sqrt{3}$" "\n\n"
        r"При вращении вокруг оси $OX$ используем формулу:" "\n"
        r"$S=2\pi\int y\sqrt{\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2}\,dt$" "\n\n"
        r"Найдём производные:" "\n"
        r"$\frac{dx}{dt}=2at,$" "\n"
        r"$y=\frac{1}{3}at(3-t^2)=at-\frac{1}{3}at^3,$" "\n"
        r"$\frac{dy}{dt}=a-at^2=a(1-t^2)$" "\n\n"
        r"Тогда" "\n"
        r"$\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2=(2at)^2+\left(a(1-t^2)\right)^2$" "\n"
        r"$=a^2(1+2t^2+t^4)=a^2(1+t^2)^2$" "\n\n"
        r"Следовательно," "\n"
        r"$\sqrt{\left(\frac{dx}{dt}\right)^2+\left(\frac{dy}{dt}\right)^2}=a(1+t^2)$" "\n\n"
        r"Подставим в формулу:" "\n"
        r"$S=2\pi\int_0^{\sqrt{3}} \frac{1}{3}at(3-t^2)\cdot a(1+t^2)\,dt$" "\n"
        r"$=\frac{2\pi a^2}{3}\int_0^{\sqrt{3}} t(3-t^2)(1+t^2)\,dt$" "\n\n"
        r"Раскроем скобки:" "\n"
        r"$(3-t^2)(1+t^2)=3+2t^2-t^4,$" "\n"
        r"$t(3-t^2)(1+t^2)=3t+2t^3-t^5$" "\n\n"
        r"Интегрируем:" "\n"
        r"$S=\frac{2\pi a^2}{3}\int_0^{\sqrt{3}}(3t+2t^3-t^5)\,dt$" "\n"
        r"$=\frac{2\pi a^2}{3}\left[\frac{3}{2} t^2+\frac{1}{2} t^4-\frac{1}{6} t^6\right]_0^{\sqrt{3}}$" "\n\n"
        r"Подставим $t=\sqrt{3}$:" "\n"
        r"$\frac{3}{2}\cdot 3+\frac{1}{2}\cdot 9-\frac{1}{6}\cdot 27=\frac{9}{2}+\frac{9}{2}-\frac{27}{6}=\frac{9}{2}$" "\n\n"
        r"Тогда" "\n"
        r"$S=\frac{2\pi a^2}{3}\cdot\frac{9}{2}=3\pi a^2$" "\n\n"
        r"$\mathbf{Ответ:}\ S=3\pi a^2$"
    )
    ax4_text.text(0.0, 1.0, text4, fontsize=13, va="top")

    fig.suptitle("Вариант 29", fontsize=20, y=0.985)
    return fig


def main() -> None:
    fig = build_figure(A)
    fig.savefig(OUTPUT_FILE, dpi=300, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()
