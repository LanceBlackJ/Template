"""Rebuild the optional gallery figure with Python and Matplotlib. No datasets required."""
from pathlib import Path
from math import exp
import matplotlib as mpl
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent

def sigmoid(z, temperature):
    return 1 / (1 + exp(-z / temperature))

def draw():
    x = [i / 40 for i in range(-240, 241)]
    with plt.style.context(str(HERE / "prism.mplstyle")):
        fig, ax = plt.subplots(layout="constrained", figsize=(5.85,3.48))
        ax.axvline(0, color="#D9DBE9", lw=0.8, zorder=0)
        for t in (0.5, 1, 2):
            y = [sigmoid(a, t) for a in x]
            assert y[len(y)//2] == .5 and all(a <= b for a,b in zip(y,y[1:]))
            ax.plot(x, y, label=rf"$T={t}$")
        ax.set(xlim=(-6,6), ylim=(-.03,1.035), xticks=range(-6,7,2),
               yticks=[0,.25,.5,.75,1], xlabel=r"$z$", ylabel=r"$p_T(z)$")
        ax.legend(loc="lower right", handlelength=2.8, fontsize=12)
        fig.savefig(HERE / "sigmoid.pdf", metadata={"Title":"Temperature-scaled sigmoid"})
        plt.close(fig)

if __name__ == "__main__":
    draw()
