# -*- coding: utf-8 -*-
"""Convertit les formules écrites en texte (fractions a/b, √, indices x_n, exposants unicode…)
en LaTeX \\( … \\) pour KaTeX : vraies fractions (barre horizontale), radical couvrant l'expression,
indices au lieu des underscores. Utilisé par tools/generer-fiches-lycee.py et tools/mathifier-fiches.py.
Les nœuds de texte déjà en LaTeX, le SVG, les scripts et les styles ne sont pas touchés."""
import re, html as _h

SUP = {"⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "⁺": "+", "⁻": "-", "ⁿ": "n", "ᵖ": "p", "ᵏ": "k", "ⁱ": "i", "ˣ": "x", "ᵉ": "e", "ᵃ": "a", "ᵐ": "m", "ᵗ": "t", "ᵇ": "b", "ʸ": "y"}
SUB = {"₀": "0", "₁": "1", "₂": "2", "₃": "3", "₄": "4", "₅": "5", "₆": "6", "₇": "7", "₈": "8", "₉": "9", "₊": "+", "₋": "-", "ₙ": "n", "ᵢ": "i", "ₖ": "k", "ₚ": "p", "ₐ": "a", "ₑ": "e", "ₜ": "t", "ₓ": "x", "ₘ": "m", "ⱼ": "j"}
SYM = {"−": "-", "×": r"\times ", "÷": r"\div ", "±": r"\pm ", "≤": r"\leq ", "≥": r"\geq ", "≠": r"\neq ", "≈": r"\approx ", "∈": r"\in ", "∉": r"\notin ",
       "⊂": r"\subset ", "∪": r"\cup ", "∩": r"\cap ", "∖": r"\setminus ", "∞": r"\infty ", "→": r"\to ", "↦": r"\mapsto ", "⇒": r"\Rightarrow ", "⇔": r"\Leftrightarrow ",
       "∘": r"\circ ", "…": r"\dots ", "′": "'", "″": "''", "Σ": r"\sum ", "∫": r"\int ", "∅": r"\emptyset ", "°": r"^{\circ}", "‖": r"\Vert ", "·": r"\cdot ",
       "ℝ": r"\mathbb{R}", "ℕ": r"\mathbb{N}", "ℤ": r"\mathbb{Z}", "ℚ": r"\mathbb{Q}", "ℂ": r"\mathbb{C}", "ℓ": r"\ell ", "⌈": r"\lceil ", "⌉": r"\rceil ",
       "π": r"\pi ", "Δ": r"\Delta ", "α": r"\alpha ", "β": r"\beta ", "γ": r"\gamma ", "δ": r"\delta ", "ε": r"\varepsilon ", "θ": r"\theta ", "λ": r"\lambda ", "μ": r"\mu ",
       "σ": r"\sigma ", "φ": r"\varphi ", "ω": r"\omega ", "Ω": r"\Omega ", "ρ": r"\rho ", "Φ": r"\Phi ", "Γ": r"\Gamma ", "Σ": r"\sum ", "τ": r"\tau ", "κ": r"\kappa "}
FUNCS = {"cos", "sin", "tan", "lim", "ln", "exp", "max", "min", "det", "arg", "sup", "inf", "mod", "cotan", "Re", "Im", "pgcd", "ppcm", "card"}
ALLOW_LOWER = {"ax", "bx", "cx", "ay", "by", "cy", "xy", "dx", "dy", "dt", "kx", "mx", "nx", "ab", "ac", "bc", "id", "pq", "uv", "xz", "yz", "at", "ci", "cz", "az", "bz", "ku", "kv", "ib", "ab", "ba", "ac", "ca", "cb", "yx", "zx", "zy", "xz", "iz", "Bt", "iy", "Ae", "Be", "Ce", "Ax", "Bx", "ar", "br", "cr", "ex", "xx", "yy", "zz"}
STOPCAP = {"Le", "La", "Les", "Un", "Une", "Si", "On", "Il", "En", "Au", "Ce", "Se", "De", "Du", "Et", "Ou", "Or", "Ni", "Je", "Tu", "Ma", "Mon", "Ton", "Son", "Des", "Elle", "Ils", "Par", "Pour", "Sur", "Dans", "Mais", "Car", "Donc", "Ici", "Pas", "Que", "Qui", "Ses", "Ces", "Mes", "Tes", "Aux", "Nos", "Vos", "Cet", "Cette", "Sa", "Ta", "Me", "Te", "Ne", "Y"}
OPS = set("+−=<>≤≥≠±×÷/⇒⇔→∈∉∪∩∘…↦≈-∖⊂")
ALLOWED = re.compile(r"^[ÂĀĒĪŌŪA-Za-z0-9\u0370-\u03ff()\[\]{}+\-−×÷=<>≤≥≠±≈/^_√∞…′'|‖∈∉⊂∪∩∖″→↦⇒⇔∘,;:.*!Σ∫∅·⌈⌉⁺⁻ℝℕℤℚℂℓ°₀-₉₀₁₂₃₄₅₆₇₈₉₊₋ₙᵢₖₚₐₑₜₓₘⱼ⁰-⁹⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿᵖᵏⁱˣᵉᵃᵐᵗᵇʸ\u20d7\u0304]+$")
TRIGGER = re.compile(r"Ā|Â|\b[a-zA-Z]\([^)]*\)|[√^_]|[₀₁₂₃₄₅₆₇₈₉₊₋ₙᵢₖₚₐₑₜₓₘⱼ⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿᵖᵏⁱˣᵉᵃᵐᵗᵇʸ]|\u20d7|\u0304|[Σ∫]|\blim\b|\S/\S|\S\s/\s\S")

OPEN, CLOSE = "\u27e6", "\u27e7"

def _match_fwd(s, i, o, c):
    d = 0
    for j in range(i, len(s)):
        if s[j] == o: d += 1
        elif s[j] == c:
            d -= 1
            if d == 0: return j
    return -1

def _match_bwd(s, i, o, c):
    d = 0
    for j in range(i, -1, -1):
        if s[j] == c: d += 1
        elif s[j] == o:
            d -= 1
            if d == 0: return j
    return -1

def _is_atomch(ch):
    return ch.isalnum() or ch in "′'Δπ."  # '.' : décimales, vérifié ailleurs

def _grab_right(s, i):
    n = len(s); j = i
    if j < n and s[j] in "-−" : j += 1
    while j < n:
        c = s[j]
        if c == "(":
            k = _match_fwd(s, j, "(", ")")
            if k < 0: break
            j = k + 1
        elif c == "\\":
            m = re.match(r"\\[a-zA-Z]+", s[j:]); 
            if not m: break
            j += m.end()
            while j < n and s[j] == OPEN:
                k = _match_fwd(s, j, OPEN, CLOSE); j = k + 1 if k >= 0 else n
        elif c == OPEN:
            k = _match_fwd(s, j, OPEN, CLOSE); j = k + 1 if k >= 0 else n
        elif c == "|" and s.find("|", j + 1) > 0 and j > i - 1:
            j = s.find("|", j + 1) + 1
        elif c in "^_":
            j += 1
            if j < n and s[j] == OPEN:
                k = _match_fwd(s, j, OPEN, CLOSE); j = k + 1 if k >= 0 else n
            elif j < n and (s[j].isalnum() or s[j] in "+-"): j += 1
        elif c.isalnum() or c in "′'Δπ\u20d7\u0304":
            j += 1
        elif c in ".," and j + 1 < n and s[j + 1].isdigit() and j > i and s[j - 1].isdigit():
            j += 1
        else:
            break
    return j

def _grab_left(s, i):  # i : index du dernier caractère de l'opérande
    j = i
    while j >= 0:
        c = s[j]
        if c == ")":
            k = _match_bwd(s, j, "(", ")")
            if k < 0: break
            j = k - 1
        elif c == CLOSE:
            while j >= 0 and s[j] == CLOSE:
                k = _match_bwd(s, j, OPEN, CLOSE)
                if k < 0: return j + 1
                j = k - 1
            m = re.search(r"\\[a-zA-Z]+$", s[:j + 1])
            if m: j = m.start() - 1
            elif j >= 0 and s[j] in "^_": j -= 1
        elif c == "|" and s.rfind("|", 0, j) >= 0:
            j = s.rfind("|", 0, j) - 1
        elif c in "^_":
            j -= 1
        elif c.isalnum() or c in "′'Δπ\u20d7\u0304":
            j -= 1
        elif c in ".," and j - 1 >= 0 and s[j - 1].isdigit() and j + 1 <= i and s[j + 1].isdigit():
            j -= 1
        else:
            break
    return j + 1

def _strip_par(x):
    if x.startswith("(") and x.endswith(")") and _match_fwd(x, 0, "(", ")") == len(x) - 1:
        return x[1:-1]
    return x

# Unités écrites en oblique (m/s, J/kg, kg/m³) : une unité n'est pas une opération, la barre reste oblique.
_UBASE = r"(?:[kMmcnpµμ]?(?:Ω|Hz|V|A|W|J|N|g|s|m|L|mol|Pa|K|eV|bar)|min|°C)"
_UEXP2 = r"(?:[⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+|\^\u27e6[0-9+\-]+\u27e7)?"
UNIT_OPERAND = re.compile(r"^" + _UBASE + _UEXP2 + r"(?:·" + _UBASE + _UEXP2 + r")*$")
def _unit_body(u):
    u = u.replace("µ", "μ").replace("·", "\\cdot ").replace("Ω", "\\Omega ").replace("μ", "\\mu ")
    return re.sub(r"[⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda x: "^" + OPEN + "".join(SUP[c] for c in x.group()) + CLOSE, u)
def _unit_slash(num, den):
    return "\\mathrm" + OPEN + _unit_body(num) + "\u2215" + _unit_body(den) + CLOSE

def _fractions(s):
    guard = 0
    while "/" in s and guard < 200:
        guard += 1
        i = s.index("/")
        a = i
        while a > 0 and s[a - 1] == " ": a -= 1
        b = i + 1
        while b < len(s) and s[b] == " ": b += 1
        spaced_l, spaced_r = a != i, b != i + 1
        if spaced_l != spaced_r: a, b = i, i + 1
        L = _grab_left(s, a - 1) if a > 0 else a
        R = _grab_right(s, b)
        if L >= a or R <= b:  # pas d'opérande : on neutralise ce slash
            s = s[:i] + "\u2215" + s[i + 1:]; continue
        num, den = _strip_par(s[L:a]), _strip_par(s[b:R])
        if UNIT_OPERAND.match(num) and UNIT_OPERAND.match(den):
            s = s[:L] + _unit_slash(num, den) + s[R:]
            continue
        s = s[:L] + f"\\frac{OPEN}{num}{CLOSE}{OPEN}{den}{CLOSE}" + s[R:]
    return s.replace("\u2215", "/")

def _roots(s):
    while "√" in s:
        i = s.rindex("√")
        j = i + 1
        if j < len(s) and s[j] == "(":
            k = _match_fwd(s, j, "(", ")")
            if k < 0: s = s[:i] + "SQRT?" + s[j:]; continue
            inner = s[j + 1:k]; end = k + 1
        else:
            end = _grab_right(s, j)
            inner = s[j:end]
        s = s[:i] + f"\\sqrt{OPEN}{inner}{CLOSE}" + s[end:]
    return s

def _braces_protect(s):
    for tag in ("_{", "^{"):
        out = ""; i = 0
        while True:
            k = s.find(tag, i)
            if k < 0: out += s[i:]; break
            m = _match_fwd(s, k + 1, "{", "}")
            if m < 0: out += s[i:]; break
            out += s[i:k] + tag[0] + OPEN + s[k + 2:m] + CLOSE; i = m + 1
        s = out
    return s


# formules chimiques : H₂O, CO₂, H₃O⁺, Fe²⁺, CH₃COOH, (−CH₂−CH₂−)ₙ … composées en romain
CHEM = re.compile(r"(?<![A-Za-z0-9])((?:[A-Z][a-z]?[₀-₉]*|\([A-Z][A-Za-z₀-₉]*\)[₀-₉]*)+)((?:[⁰¹²³⁴⁵⁶⁷⁸⁹]*[⁺⁻])?)(?![A-Za-z0-9])")
ELEM = {"H","He","Li","Be","B","C","N","O","F","Ne","Na","Mg","Al","Si","P","S","Cl","Ar","K","Ca","Ti","Cr","Mn","Fe","Co","Ni","Cu","Zn","Br","Ag","I","Ba","Au","Hg","Pb","Sn","Pt","V","U","Cs","Rn","Ra","Sr","Li","R","A","X"}
ORG = {"H","C","N","O","S","P","Cl","F","Br","I","R"}
def _is_chem(body, ch):
    els = re.findall(r"[A-Z][a-z]?", re.sub(r"\(|\)", "", body))
    if not els or any(e not in ELEM for e in els): return False
    if ch: return True
    subs = [bool(re.match(r"[₀-₉]", x)) for x in re.findall(r"[A-Z][a-z]?([₀-₉]*)", body)]
    if len(els) == 1: return els[0] in {"O","H","N","F","Cl","Br","I","S","P"} and re.search(r"[₂-₉]", body) is not None
    if all(re.findall(r"[A-Z][a-z]?([₀-₉]+)", body)) and len(re.findall(r"[A-Z][a-z]?([₀-₉]+)", body)) == len(els):
        return set(els) <= ORG
    return True
def _chem_tex(m):
    body, ch = m.group(1), m.group(2)
    if not re.search(r"[₀-₉⁺⁻]", body + ch):
        return m.group(0)
    if not _is_chem(body, ch):
        return m.group(0)
    t = re.sub(r"[₀-₉]+", lambda x: "_" + OPEN + "".join(SUB[c] for c in x.group()) + CLOSE, body)
    t += re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+", lambda x: "^" + OPEN + "".join(SUP[c] for c in x.group()) + CLOSE, ch) if ch else ""
    return "\\mathrm" + OPEN + t + CLOSE

# unités SI composées en romain (physique-chimie) : 25 m, 2 kΩ, 15 m·s⁻¹, 0,10 mol·L⁻¹
UNITS = False
_U1 = r"(?:[kMmcµμnp]?(?:Ω|Hz|V|A|W|F|H|J|N|T|g|s|m|L|mol|eV)|min|°C|K)"
_UEXP = r"(?:[⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)?"
UNIT_RE = re.compile(r"(?<=[0-9])( ?)(" + _U1 + _UEXP + r"(?:[·/]" + _U1 + _UEXP + r")*)(?![A-Za-zÀ-ÿ'₀-₉])")
def _unit_tex(m):
    u = m.group(2).replace("µ", "μ")
    u = re.sub(r"[⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda x: "^" + OPEN + "".join(SUP[c] for c in x.group()) + CLOSE, u)
    u = u.replace("Ω", "\\Omega ").replace("μ", "\\mu ").replace("·", "\\cdot ")
    return "\\," + "\\mathrm" + OPEN + u + CLOSE

def to_tex(run):
    s = run.replace("Ā", "A\u0304").replace("Â", "\\widehat" + OPEN + "A" + CLOSE).replace("B̄", "B\u0304").replace("\u00a0", " ").replace("\u202f", " ")
    if UNITS: s = UNIT_RE.sub(_unit_tex, s)
    s = CHEM.sub(_chem_tex, s)
    s = re.sub(r"(?<=[0-9])ᵉ", lambda m: "^" + OPEN + "\\mathrm" + OPEN + "e" + CLOSE + CLOSE, s)
    s = re.sub(r"_([a-z]{2,6})\b", lambda m: "_" + OPEN + "\\mathrm" + OPEN + m.group(1) + CLOSE + CLOSE, s)
    s = _braces_protect(s)
    for tag in "^_":
        i = 0
        while True:
            k = s.find(tag + "(", i)
            if k < 0: break
            m = _match_fwd(s, k + 1, "(", ")")
            if m < 0: break
            s = s[:k] + tag + OPEN + s[k + 2:m] + CLOSE + s[m + 1:]
            i = k + 1
    s = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿᵖᵏⁱˣᵉᵃᵐᵗᵇʸ]+", lambda m: "^" + OPEN + "".join(SUP[c] for c in m.group()) + CLOSE, s)
    s = re.sub(r"[₀₁₂₃₄₅₆₇₈₉₊₋ₙᵢₖₚₐₑₜₓₘⱼ]+", lambda m: "_" + OPEN + "".join(SUB[c] for c in m.group()) + CLOSE, s)
    s = s.replace("{", r"\{").replace("}", r"\}")
    s = _roots(s)
    s = re.sub(r"([A-Za-z]{2,3})\u20d7", lambda m: f"\\overrightarrow{OPEN}{m.group(1)}{CLOSE}", s)
    s = re.sub(r"([A-Za-z])\u20d7", lambda m: f"\\vec{OPEN}{m.group(1)}{CLOSE}", s)
    s = re.sub(r"([A-Za-z])\u0304", lambda m: f"\\bar{OPEN}{m.group(1)}{CLOSE}", s)
    s = re.sub(r"([_^])(\\(?:bar|vec)" + OPEN + r"[^" + CLOSE + r"]*" + CLOSE + ")", lambda m: m.group(1) + OPEN + m.group(2) + CLOSE, s)
    s = _fractions(s)
    s = "".join(SYM.get(c, c) for c in s)
    s = re.sub(r"(?<![\\A-Za-z])(cos|sin|tan|lim|ln|exp|max|min|det|arg|sup|inf)(?![A-Za-z])", lambda m: "\\" + m.group(1) + " ", s)
    s = s.replace("\\lim ", "\\lim\\limits ") if False else s
    s = s.replace(OPEN, "{").replace(CLOSE, "}")
    # parenthèses autour d'une fraction : \left( \right)
    out, i = "", 0
    while i < len(s):
        if s[i] == "(" and (i == 0 or s[i - 1] != "\\"):
            k = _match_fwd(s, i, "(", ")")
            if k > 0 and "\\frac" in s[i:k] and "\\left" not in s[max(0, i - 6):i]:
                out += "\\left(" + s[i + 1:k] + "\\right)"; i = k + 1; continue
        out += s[i]; i += 1
    return re.sub(r"\s+", " ", out).strip()

_PUNCT_END = ".,;:!?"

def _is_math_token(tok):
    core = tok.rstrip(_PUNCT_END)
    if not core:
        return False
    if re.fullmatch(r"[A-Za-z]{2,}/[A-Za-z]{2,}", core):
        return False
    if core in {"·", "•", "–", "—"} or re.match(r"^[dDlLnNsStTcCmMjJ]['’]([A-Za-zÀ-ÿ].*)?$", core):
        return False
    if core in OPS or core in {"−"}:
        return True
    if re.fullmatch(CHEM.pattern.replace("(?<![A-Za-z0-9])", "").replace("(?![A-Za-z0-9])", ""), core) and re.search(r"[₀-₉⁺⁻]", core):
        return True
    if not ALLOWED.match(core):
        return False
    core_w = re.sub(r"[\^_]\([^()]*\)", "^X", core)
    for w in re.findall(r"[A-Za-z]{2,}", core_w):
        if w in FUNCS or w in ALLOW_LOWER: continue
        if UNITS and w in {"mol", "min", "Hz", "eV", "kHz", "MHz", "mmol", "kg", "ms", "cm", "mm", "km", "kV", "mA", "mV", "kW", "mH", "nF", "pF", "mF", "kJ", "MeV"}: continue
        if re.search(re.escape(w) + r"[\^_²³ⁿ]", core): continue
        if re.fullmatch(r"[A-Z]{1,3}[a-z]?", w) and w not in STOPCAP: continue
        if w.isupper() and len(w) <= 3: continue
        return False
    return True

def _convert_text(text):
    parts = re.split(r"(\s+)", text)
    parts = [q for p in parts for q in (re.split(r"(?<=^[dDlLnNsStTcCmMjJ]['’])(?=[A-Z])", p) if not p.isspace() else [p])]
    toks = [(p, (not p.isspace()) and _is_math_token(p)) for p in parts if p != ""]
    for k, (p, m) in enumerate(toks):
        if p == ";" and k >= 2 and k + 2 < len(toks) + 0 and toks[k - 2][1] and toks[k + 2][1]:
            toks[k] = (p, True)
    out, i = [], 0
    while i < len(toks):
        p, m = toks[i]
        if not m:
            out.append(p); i += 1; continue
        j = i
        while j + 1 < len(toks) and (toks[j + 1][1] or (toks[j + 1][0].isspace() and j + 2 < len(toks) and toks[j + 2][1])):
            j += 1
        seg = toks[i:j + 1]
        # retirer les tokens de tête/queue qui ne sont que de la ponctuation/espaces
        while seg and seg[-1][0].isspace(): seg.pop()
        words = [t for t, _ in seg if not t.isspace()]
        run = "".join(t for t, _ in seg)
        tail = ""
        while run and run[-1] in _PUNCT_END:
            tail = run[-1] + tail; run = run[:-1]
        trig = TRIGGER.search(run) is not None
        lonely = len(words) == 1 and not trig
        only_ops = all(w.rstrip(_PUNCT_END) in OPS for w in words) and len(words) == 1
        needs = trig or re.search(r"[=<>+−\-×±≤≥≠≈∈∉→⇒⇔(]", run) is not None
        if lonely or only_ops or not run.strip() or not needs:
            out.append("".join(t for t, _ in seg)); i = j + 1; continue
        # un seul mot sans déclencheur : on ne convertit pas ; sinon on convertit
        try:
            tex = to_tex(run)
            if "SQRT?" in tex: raise ValueError(run)
        except ValueError:
            out.append("".join(t for t, _ in seg)); i = j + 1; continue
        out.append("\\(" + tex + "\\)" + tail)
        i = j + 1
    return "".join(out)

_TAG = re.compile(r"(<[^>]+>)")
_SKIP_OPEN = re.compile(r"<(svg|script|style|title|code|pre|button|textarea)\b", re.I)
_SKIP_CLOSE = re.compile(r"</(svg|script|style|title|code|pre|button|textarea)>", re.I)

def mathify_html(doc):
    """Convertit les nœuds de texte du <body> de la page."""
    b = doc.find("<body")
    head, body = (doc[:b], doc[b:]) if b >= 0 else ("", doc)
    # <sub>/<sup> existants → _{…} / ^{…} (hors SVG, code…), repris ensuite par le convertisseur
    body = re.sub(r"(?<=[\w)\]′'])<sub>([^<]{1,12})</sub>", lambda m: "_{" + m.group(1) + "}", body)
    body = re.sub(r"(?<=[\w)\]′'])<sup>([^<]{1,12})</sup>", lambda m: "^{" + m.group(1) + "}", body)
    out, depth = [], 0
    for chunk in _TAG.split(body):
        if chunk.startswith("<") and chunk.endswith(">"):
            if _SKIP_OPEN.match(chunk): depth += 1
            elif _SKIP_CLOSE.match(chunk): depth = max(0, depth - 1)
            out.append(chunk); continue
        if depth or not chunk.strip() or "\\(" in chunk or "\\[" in chunk:
            out.append(chunk); continue
        t = _h.unescape(chunk)
        new = _convert_text(t)
        out.append(new.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") if new != t else chunk)
    return head + "".join(out)

if __name__ == "__main__":
    import sys
    for a in sys.argv[1:]:
        print(a, "->", _convert_text(a))
