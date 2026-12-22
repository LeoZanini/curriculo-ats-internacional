#!/usr/bin/env python3
"""Checa se um curriculo em PDF e lido corretamente por sistemas ATS.

Uso:
    python scripts/check_ats.py resume.pdf resume.tex

Le o PDF como texto (do mesmo jeito que um ATS faz), compara com o .tex de
origem e da uma nota de 0 a 100 para a parte TECNICA (o PDF ser legivel).
A nota de "match" com uma vaga especifica depende das palavras-chave da vaga:
isso e trabalho da etapa de adaptacao (veja o README).
"""

import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

try:
    from pypdf import PdfReader
except ImportError:
    print("ERRO: falta a biblioteca pypdf. Rode o instalador (scripts/install) ou: python -m pip install pypdf")
    sys.exit(2)

BAD_CHARS = {
    "\ufb00": "ligadura 'ff'",
    "\ufb01": "ligadura 'fi'",
    "\ufb02": "ligadura 'fl'",
    "\ufb03": "ligadura 'ffi'",
    "\ufb04": "ligadura 'ffl'",
    "\u2018": "aspas curvas",
    "\u2019": "apostrofo curvo",
    "\u201c": "aspas curvas",
    "\u201d": "aspas curvas",
    "\u2013": "en dash (use hifen ou 'to')",
    "\u2014": "em dash (use virgula, dois pontos ou ponto)",
    "\u223c": "til matematico (escreva 'about')",
    "\u2212": "sinal de menos matematico",
    "\u00ad": "hifen invisivel",
    "\ufffd": "caractere quebrado",
}

REQUIRED_SECTIONS = {
    "Summary": ["summary", "profile"],
    "Skills": ["skills"],
    "Experience": ["experience"],
    "Education": ["education"],
}

ACCENTS = re.compile(r"\\[`'^\"~=.]\{?([A-Za-z])\}?")
CEDILLA = re.compile(r"\\c\{([A-Za-z])\}")


def strip_accents(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def words(text: str) -> set:
    text = strip_accents(text).lower()
    return set(re.findall(r"[^\W\d_]{3,}", text))


def tex_visible_text(tex: str) -> str:
    body = tex.split(r"\begin{document}", 1)[-1].split(r"\end{document}", 1)[0]
    body = re.sub(r"(?<!\\)%.*", "", body)
    body = re.sub(r"\\href\{[^}]*\}", "", body)
    body = re.sub(r"\\(begin|end)\{[^}]*\}", " ", body)
    body = ACCENTS.sub(r"\1", body)
    body = CEDILLA.sub(r"\1", body)
    body = re.sub(r"\\\\(\[[^\]]*\])?", " ", body)
    body = re.sub(r"\\([&%$#_{}])", r"\1", body)
    body = re.sub(r"\\[a-zA-Z]+\*?", " ", body)
    return body


def pdftotext_text(pdf: Path):
    exe = shutil.which("pdftotext")
    if not exe:
        return None
    try:
        out = subprocess.run([exe, "-enc", "UTF-8", str(pdf), "-"], capture_output=True, timeout=60)
        return out.stdout.decode("utf-8", errors="replace")
    except Exception:
        return None


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except Exception:
            pass
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    pdf = Path(sys.argv[1])
    tex = Path(sys.argv[2]) if len(sys.argv) > 2 else pdf.with_suffix(".tex")
    if not pdf.exists():
        print(f"ERRO: nao achei {pdf}. Compile primeiro com: tectonic {tex.name}")
        return 2

    reader = PdfReader(str(pdf))
    pages = len(reader.pages)
    texts = {"pypdf": "\n".join((p.extract_text() or "") for p in reader.pages)}
    alt = pdftotext_text(pdf)
    if alt is not None:
        texts["pdftotext"] = alt
    main_text = texts["pypdf"]

    results = []

    def check(name, points, ok, detail=""):
        got = points if ok is True else (ok if isinstance(ok, (int, float)) and ok is not False else 0)
        results.append((name, points, max(0, min(points, got)), detail))

    check("Texto extraivel (nao e imagem)", 15, len(main_text.strip()) > 300,
          f"{len(main_text.strip())} caracteres extraidos")

    check("No maximo 2 paginas", 10, pages <= 2, f"{pages} pagina(s)")

    found_bad = {}
    for engine, text in texts.items():
        for ch, desc in BAD_CHARS.items():
            if ch in text:
                found_bad[desc] = found_bad.get(desc, 0) + text.count(ch)
    check("Sem caracteres que quebram ATS", 15, not found_bad,
          ", ".join(f"{d} ({n}x)" for d, n in found_bad.items()) or "ok")

    if tex.exists():
        src = words(tex_visible_text(tex.read_text(encoding="utf-8")))
        problems = []
        for engine, text in texts.items():
            got = words(text)
            missing = sorted(src - got)
            glued = sorted(w for w in got - src if len(w) >= 3)
            if missing:
                problems.append(f"[{engine}] palavras do .tex que sumiram ou foram partidas: {', '.join(missing[:12])}")
            if glued:
                problems.append(f"[{engine}] palavras coladas ou estranhas no PDF: {', '.join(glued[:12])}")
        n = sum(1 for _ in problems)
        check("Palavras inteiras (nada partido ou colado)", 20, True if not problems else max(0, 20 - 10 * n),
              "\n      ".join(problems) or "ok")
    else:
        check("Palavras inteiras (nada partido ou colado)", 20, False, f"nao achei {tex} para comparar")

    email = re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", main_text)
    phone = re.search(r"\+\d{1,3}[\s\d().-]{8,}", main_text)
    linkedin = re.search(r"linkedin\.com/in/[\w-]+", main_text, re.I)
    contact_pts = (5 if email else 0) + (5 if phone else 0) + (5 if linkedin else 0)
    missing_contact = [n for n, v in (("email", email), ("telefone com +55", phone), ("LinkedIn", linkedin)) if not v]
    check("Contato: email, telefone internacional, LinkedIn", 15, contact_pts,
          "faltando: " + ", ".join(missing_contact) if missing_contact else "ok")

    lower = main_text.lower()
    missing_sections = [s for s, keys in REQUIRED_SECTIONS.items() if not any(k in lower for k in keys)]
    check("Secoes padrao (Summary, Skills, Experience, Education)", 15,
          True if not missing_sections else max(0, 15 - 5 * len(missing_sections)),
          "faltando: " + ", ".join(missing_sections) if missing_sections else "ok")

    placeholders = re.findall(r"<<[^>]*>>|TODO|lorem ipsum", main_text, re.I)
    check("Sem placeholders sobrando (<<...>>)", 10, not placeholders,
          f"{len(placeholders)} campo(s) ainda nao preenchido(s), ex: {placeholders[0][:60]}" if placeholders else "ok")

    total = sum(r[2] for r in results)
    print()
    print("=" * 64)
    print(f"  CHECAGEM ATS: {pdf.name}")
    print("=" * 64)
    for name, points, got, detail in results:
        mark = "OK " if got == points else "XX "
        print(f"  {mark} {got:>3}/{points:<3} {name}")
        if got != points and detail:
            print(f"      {detail}")
    print("-" * 64)
    print(f"  NOTA TECNICA: {total}/100")
    print("-" * 64)

    bullets = [b.strip() for b in re.split(r"\u2022", main_text)[1:]]
    if bullets:
        with_numbers = sum(1 for b in bullets if re.search(r"\d", b))
        print(f"  Dica: {with_numbers} de {len(bullets)} bullets tem numeros (metas: pelo menos metade).")
    if total == 100:
        print("  Proximo passo: suba o PDF num checador de match com a vaga (veja o README, Passo 6).")
    print()
    return 0 if total == 100 else 1


if __name__ == "__main__":
    sys.exit(main())
