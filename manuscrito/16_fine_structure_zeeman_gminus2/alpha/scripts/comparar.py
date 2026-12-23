"""Comparação posterior. Entrada: relatório reproduzido ou saída bruta em stdin."""
from decimal import Decimal as D, getcontext
from pathlib import Path
import re
import sys

getcontext().prec = 40
pi = D("3.141592653589793238462643383279502884197")
# CODATA 2022, NIST, https://physics.nist.gov/cuu/Constants/Table/allascii.txt
ref, uref = D("137.035999177"), D("0.000000021")


def compare(text):
    v0 = D(next(line.split()[-1] for line in text.splitlines()
                if line.startswith("Gauss 112 3 V:")))
    fine = text.split("Sobol 16\n", 1)[1]
    cam = pi**5/1920
    projector = 9/(8*pi**4)
    print("Vcam", cam, "déficit", cam-v0)

    def show(label, volume, ep=None):
        c = volume.sqrt().sqrt()
        inv = 1/(projector*c)
        print(f"{label}: C={c:.12f} inverso={inv:.9f} ppb={(inv/ref-1)*10**9:+.4f}")
        if ep is not None:
            err = inv*ep/c
            print(f"EP inverso={err:.4E} diferença/erro combinado={(inv-ref)/(err**2+uref**2).sqrt():.3f}")

    show("Geométrica", cam)
    show("Independente", v0)
    for label in ("Paridade par", "Grau quatro dos pares", "Pares até 8", "Todos até 8"):
        match = re.search("^"+label+r": ΔV=(\S+) C=(\S+) EP=(\S+) inverso=(\S+)", fine, re.M)
        if match is None:
            raise ValueError(label)
        dv, saved, ep, inv = map(D, match.groups())
        vol = v0+dv
        c = vol.sqrt().sqrt()
        if abs(c-saved)>D("1e-12") or abs(1/(projector*c)-inv)>D("1e-9"):
            raise ValueError("Saída inconsistente: "+label)
        show(label,vol,ep)
        if label == "Grau quatro dos pares":
            x = vol/cam-1
            y = (1+x).sqrt().sqrt()-1
            print("δV",vol-cam,"x",x,"y",y)
            print("resto linear",x/4-y,"limite",3*x*x/32)
            if not 0 <= x/4-y <= 3*x*x/32:
                raise ArithmeticError("Fora do regime da nota 08")


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]/"resultados"/"graus_pares.md"
    compare(sys.stdin.read() if sys.argv[1:] == ["-"] else path.read_text(encoding="utf-8"))
