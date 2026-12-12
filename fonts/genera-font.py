#!/usr/bin/env python3
"""Crea i caratteri virtuali "gwfell": IM Fell English con le sole cifre prese
da EB Garamond (allineate, piu' leggibili). Serve tftopl e vptovf (TeX Live).
Da eseguire nella cartella del libro: python3 -I fonts/genera-font.py
"""
import re
import subprocess
import tempfile
from pathlib import Path

FONT = {  # nome nuovo: (IM Fell, EB Garamond)
    "gwfell-n": ("IM_FELL_English_Roman-tlf-t1", "EBGaramond-Regular-lf-t1"),
    "gwfell-it": ("IM_FELL_English_Italic-tlf-t1", "EBGaramond-Italic-lf-t1"),
    "gwfell-sc": ("IM_FELL_English_SC-tlf-sc-t1", "EBGaramond-Regular-lf-t1"),
}
CIFRE = range(0o60, 0o72)


def leggi_pl(nome):
    tfm = subprocess.run(["kpsewhich", nome + ".tfm"], capture_output=True, text=True, check=True).stdout.strip()
    return subprocess.run(["tftopl", "-charcode-format=octal", tfm], capture_output=True, text=True, check=True).stdout


def blocchi(pl):
    """Divide il PL nelle sue liste di primo livello."""
    livello, inizio = 0, 0
    for i, c in enumerate(pl):
        if c == "(":
            if livello == 0:
                inizio = i
            livello += 1
        elif c == ")":
            livello -= 1
            if livello == 0:
                yield pl[inizio : i + 1]


def misure(blocco):
    return {k: float(v) for k, v in re.findall(r"\((CHAR(?:WD|HT|DP|IC)) R (-?[\d.]+)\)", blocco)}


def caratteri(pl):
    return {int(m[1], 8): misure(b) for b in blocchi(pl) if (m := re.match(r"\(CHARACTER O (\d+)", b))}


for nuovo, (fell, garamond) in FONT.items():
    pl_fell, pl_gar = leggi_pl(fell), leggi_pl(garamond)
    c_fell, c_gar = caratteri(pl_fell), caratteri(pl_gar)
    # le cifre alte quasi quanto le maiuscole di IM Fell
    scala = 0.97 * c_fell[ord("H")]["CHARHT"] / c_gar[0o60]["CHARHT"]
    out = [f"(VTITLE {nuovo})"]
    out.append(f"(MAPFONT D 0 (FONTNAME {fell}))")
    out.append(f"(MAPFONT D 1 (FONTNAME {garamond}) (FONTAT R {scala:.4f}))")
    for b in blocchi(pl_fell):
        testa = b[1:].split(None, 1)[0]
        if testa in ("FAMILY", "CODINGSCHEME", "DESIGNSIZE", "FONTDIMEN"):
            out.append(b)
        elif testa == "LIGTABLE":
            # niente crenature fra le lettere di un font e le cifre dell'altro
            out.append(re.sub(r"(\(KRN O (?:6[0-7]|7[01]) R )-?[\d.]+\)", r"\g<1>0.0)", b))
    for codice, m in sorted(c_fell.items()):
        cifra = codice in CIFRE
        if cifra:
            m = {k: v * scala for k, v in c_gar[codice].items()}
        dim = " ".join(f"({k} R {v:.6f})" for k, v in m.items())
        scelta = "(SELECTFONT D 1) " if cifra else ""
        out.append(f"(CHARACTER O {codice:o} {dim} (MAP {scelta}(SETCHAR O {codice:o})))")
    with tempfile.TemporaryDirectory() as d:
        vpl = Path(d) / f"{nuovo}.vpl"
        vpl.write_text("\n".join(out) + "\n")
        subprocess.run(["vptovf", str(vpl), f"{nuovo}.vf", f"{nuovo}.tfm"], check=True, stdout=subprocess.DEVNULL)
    print(nuovo, f"scala cifre {scala:.3f}")
