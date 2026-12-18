#!/usr/bin/env python3
"""Linter determinístico em Python 3 stdlib para postagens de Instagram (PT-BR).

Valida:
- Comprimento da legenda (ideal < 60 palavras em carrosséis; teto técnico 2200 chars)
- Prévia dos primeiros 125 caracteres (corte mobile antes de "... mais")
- Teto oficial de 5 hashtags (legenda + comentários combinados)
- Contagem de palavras por slide de carrossel e alerta de capa > 8 palavras
- Detector de termos de AI slop em PT-BR e clichês de contraste ("não é sobre X, é sobre Y")
- Detector de caracteres invisíveis Unicode (zero-width, bidi, soft hyphen, etc.)
- Aviso de travessões/meias-riscas (U+2014 e U+2013)
- Detecção de placeholders não preenchidos ({{seu dado}})
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any

CAPTION_PREVIEW_LIMIT = 125
CAPTION_MAX_CHARS = 2200
MAX_HASHTAGS = 5
COVER_MAX_WORDS = 8
SLIDE_RECOMMENDED_WORDS = 35
SLIDE_HARD_WORDS = 40
CAROUSEL_CAPTION_IDEAL_WORDS = 60
CAROUSEL_CAPTION_MAX_WORDS = 90

# Caracteres invisíveis / marcas d'água Unicode comuns
INVISIBLE_CHARS: dict[int, str] = {
    0x00AD: "SOFT HYPHEN",
    0x034F: "COMBINING GRAPHEME JOINER",
    0x061C: "ARABIC LETTER MARK",
    0x180E: "MONGOLIAN VOWEL SEPARATOR",
    0x200B: "ZERO WIDTH SPACE",
    0x200C: "ZERO WIDTH NON-JOINER",
    0x200D: "ZERO WIDTH JOINER",
    0x200E: "LEFT-TO-RIGHT MARK",
    0x200F: "RIGHT-TO-LEFT MARK",
    0x202A: "LEFT-TO-RIGHT EMBEDDING",
    0x202B: "RIGHT-TO-LEFT EMBEDDING",
    0x202C: "POP DIRECTIONAL FORMATTING",
    0x202D: "LEFT-TO-RIGHT OVERRIDE",
    0x202E: "RIGHT-TO-LEFT OVERRIDE",
    0x2060: "WORD JOINER",
    0x2061: "FUNCTION APPLICATION",
    0x2062: "INVISIBLE TIMES",
    0x2063: "INVISIBLE SEPARATOR",
    0x2064: "INVISIBLE PLUS",
    0xFEFF: "BYTE ORDER MARK / ZWNBSP",
}

# Lista calibrada de AI slop e muletas editoriais em PT-BR (regex, rótulo)
AI_SLOP_PATTERNS: list[tuple[str, str]] = [
    (r"\bnão é sobre\b.{1,60}\bé sobre\b", "fórmula batida: 'não é sobre X, é sobre Y'"),
    (r"\bmais do que\b[^.,;!?\n]{1,40},\s*(?:é|trata-se de)\b", "fórmula batida: 'mais do que X, é Y'"),
    (r"\bnão\s+[a-zà-öø-ÿ]+\s+[^.,;!?\n]{1,45},\s*(?:apenas|só|mas\s+sim)\s+[a-zà-öø-ÿ]+", "antítese clichê de IA: 'não [verbo] X, apenas/só [verbo] Y'"),
    (r"\bescolhas sustentáveis\b", "abstração genérica: 'escolhas sustentáveis'"),
    (r"\brotina real\b", "abstração genérica: 'rotina real'"),
    (r"\bcobra a conta\b", "clichê gasto: 'cobra a conta'"),
    (r"\bobserve o gatilho\b", "conselho vago de coach: 'observe o gatilho'"),
    (r"\bciclo tudo ou nada\b", "clichê genérico: 'ciclo tudo ou nada'"),
    (r"\bfaz toda a diferença\b", "clichê vazio: 'faz toda a diferença'"),
    (r"\bno mundo de hoje\b", "abertura clichê: 'no mundo de hoje'"),
    (r"\bna era digital\b", "abertura clichê: 'na era digital'"),
    (r"\bem um cenário cada vez mais\b", "abertura clichê: 'em um cenário cada vez mais'"),
    (r"\bvamos mergulhar\b", "muleta de IA: 'vamos mergulhar'"),
    (r"\bvocê já parou para pensar\b", "abertura clichê: 'você já parou para pensar'"),
    (r"\bdivisor de águas\b", "clichê inflado: 'divisor de águas'"),
    (r"\brevolucionári[oa]s?\b", "adjetivo inflado: 'revolucionário'"),
    (r"\bdisruptiv[oa]s?\b", "adjetivo inflado: 'disruptivo'"),
    (r"\btransformador(?:a|es|as)?\b", "adjetivo inflado: 'transformador'"),
    (r"\bholístic[oa]s?\b", "buzzword vazia: 'holístico'"),
    (r"\bsinérgic[oa]s?\b", "buzzword vazia: 'sinérgico'"),
    (r"\bexponencial\b", "adjetivo inflado: 'exponencial'"),
    (r"\bimprescindíve(?:l|is)\b", "adjetivo inflado: 'imprescindível'"),
    (r"\bextraordinári[oa]s?\b", "adjetivo inflado: 'extraordinário'"),
    (r"\bem conclusão\b", "fechamento robótico: 'em conclusão'"),
    (r"\bem resumo\b", "fechamento robótico: 'em resumo'"),
    (r"\bpor fim,? mas não menos importante\b", "fechamento robótico: 'por fim, mas não menos importante'"),
    (r"\bfica a reflexão\b", "fechamento clichê: 'fica a reflexão'"),
    (r"\bsegredo revelado\b", "clickbait/slop: 'segredo revelado'"),
    (r"\bdesbloquei[ea]\b", "tradução literal/slop: 'desbloqueie'"),
    (r"\bpotencializ[ea](?:r|m)?\b", "verbo abstrato: 'potencialize'"),
    (r"\belev[ea] seus resultados\b", "promessa genérica: 'eleve seus resultados'"),
    (r"\baqui está o que ninguém te conta\b", "clichê de gancho: 'o que ninguém te conta'"),
    (r"\bmarque \d+ amigos\b", "engagement bait: 'marque X amigos'"),
]

# Ignora cores hex (#FFF, #FFFFFF) e fragmentos de URL
URL_RE = re.compile(r"(?:https?://|www\.)[^\s<>]+", re.IGNORECASE)
HASHTAG_RE = re.compile(
    r"(?<![\w/])#(?!(?:[0-9A-Fa-f]{3}|[0-9A-Fa-f]{6})\b)([A-Za-zÀ-ÖØ-öø-ÿ0-9_]+)"
)
WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9]+(?:[-'][A-Za-zÀ-ÖØ-öø-ÿ0-9]+)*")
PLACEHOLDER_RE = re.compile(r"\{\{[^}]+\}\}")


def count_words(text: str) -> int:
    return len(WORD_RE.findall(unicodedata.normalize("NFC", text)))


def extract_hashtags(text: str) -> list[str]:
    normalized = unicodedata.normalize("NFC", text)
    without_urls = URL_RE.sub(" ", normalized)
    return HASHTAG_RE.findall(without_urls)


def find_invisible_chars(text: str) -> list[dict[str, Any]]:
    hits: list[dict[str, Any]] = []
    for idx, ch in enumerate(text):
        code = ord(ch)
        if code in INVISIBLE_CHARS or unicodedata.category(ch) == "Cf":
            hits.append(
                {
                    "index": idx,
                    "codepoint": f"U+{code:04X}",
                    "name": INVISIBLE_CHARS.get(code, unicodedata.name(ch, "FORMAT_CHAR")),
                }
            )
    return hits


def find_ai_slop(text: str, location: str) -> list[dict[str, str]]:
    hits: list[dict[str, str]] = []
    for pattern, label in AI_SLOP_PATTERNS:
        for match in re.finditer(pattern, text, flags=re.IGNORECASE):
            hits.append(
                {
                    "location": location,
                    "label": label,
                    "excerpt": match.group(0),
                }
            )
    return hits


def load_input(path: str) -> dict[str, Any]:
    raw = Path(path).read_text(encoding="utf-8")
    if path.lower().endswith(".json"):
        if not raw.strip():
            raise ValueError("Arquivo JSON vazio.")
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise ValueError("O arquivo JSON deve conter um objeto na raiz.")
        for key in ("format", "caption", "comments"):
            val = data.get(key)
            if val is not None and not isinstance(val, str):
                raise ValueError(f"Campo '{key}' no JSON deve ser string ou null.")
        slides = data.get("slides")
        if slides is not None and not isinstance(slides, list):
            raise ValueError("Campo 'slides' no JSON deve ser uma lista.")
        if isinstance(slides, list):
            for idx, slide in enumerate(slides, start=1):
                if not isinstance(slide, (str, dict)):
                    raise ValueError(f"Slide {idx} no JSON deve ser string ou objeto.")
                if isinstance(slide, dict):
                    for skey in ("headline", "body"):
                        sval = slide.get(skey)
                        if sval is not None and not isinstance(sval, str):
                            raise ValueError(f"Campo '{skey}' do slide {idx} deve ser string ou null.")
        return data
    return parse_text_post(raw)


def parse_text_post(raw: str) -> dict[str, Any]:
    """Lê texto livre ou markdown simples com seções opcionais."""
    data: dict[str, Any] = {
        "format": "carousel",
        "caption": raw.strip(),
        "comments": "",
        "slides": [],
    }
    # Suporta blocos marcados por [SLIDE N] ou ---
    if re.search(r"^\s*\[SLIDE\s+\d+\]", raw, flags=re.IGNORECASE | re.MULTILINE):
        parts = re.split(
            r"^\s*\[(SLIDE\s+\d+|LEGENDA|CAPTION|COMENT[AÁ]RIOS?|COMMENTS)\]\s*$",
            raw,
            flags=re.IGNORECASE | re.MULTILINE,
        )
        slides: list[dict[str, str]] = []
        caption_parts: list[str] = []
        comment_parts: list[str] = []
        for i in range(1, len(parts), 2):
            tag = parts[i].upper()
            body = parts[i + 1].strip() if i + 1 < len(parts) else ""
            if tag.startswith("SLIDE"):
                lines = [ln.strip() for ln in body.splitlines() if ln.strip()]
                headline = lines[0] if lines else ""
                rest = " ".join(lines[1:]) if len(lines) > 1 else ""
                slides.append({"headline": headline, "body": rest})
            elif tag in {"LEGENDA", "CAPTION"}:
                caption_parts.append(body)
            elif tag.startswith("COMENT"):
                comment_parts.append(body)
        if slides:
            data["slides"] = slides
        data["caption"] = "\n".join(caption_parts).strip()
        data["comments"] = "\n".join(comment_parts).strip()
    return data


def lint_post(data: dict[str, Any]) -> dict[str, Any]:
    raw_format = data.get("format")
    raw_caption = data.get("caption")
    raw_comments = data.get("comments")
    raw_slides = data.get("slides")
    if raw_format is not None and not isinstance(raw_format, str):
        raise ValueError("Campo 'format' deve ser string ou null.")
    if raw_caption is not None and not isinstance(raw_caption, str):
        raise ValueError("Campo 'caption' deve ser string ou null.")
    if raw_comments is not None and not isinstance(raw_comments, str):
        raise ValueError("Campo 'comments' deve ser string ou null.")
    if raw_slides is not None and not isinstance(raw_slides, list):
        raise ValueError("Campo 'slides' deve ser uma lista.")

    post_format = (raw_format or "carousel").lower()
    caption = raw_caption or ""
    comments = raw_comments or ""
    slides = raw_slides or []

    errors: list[str] = []
    warnings: list[str] = []
    slop_hits: list[dict[str, str]] = []
    invisible_hits: list[dict[str, Any]] = []
    slide_reports: list[dict[str, Any]] = []

    # 1. Legenda e janela de 125 caracteres
    caption_chars = len(caption)
    caption_words = count_words(caption)
    preview_125 = caption[:CAPTION_PREVIEW_LIMIT].replace("\n", " / ")
    is_truncated = caption_chars > CAPTION_PREVIEW_LIMIT

    if caption_chars > CAPTION_MAX_CHARS:
        errors.append(
            f"Legenda excede o limite técnico do Instagram ({caption_chars} > {CAPTION_MAX_CHARS} caracteres)."
        )

    if post_format in {"carousel", "carrossel"}:
        if caption_words > CAROUSEL_CAPTION_MAX_WORDS:
            errors.append(
                f"Legenda de carrossel muito longa ({caption_words} palavras; acima de {CAROUSEL_CAPTION_MAX_WORDS} compete com o deslize)."
            )
        elif caption_words > CAROUSEL_CAPTION_IDEAL_WORDS:
            warnings.append(
                f"Legenda de carrossel acima da faixa ideal ({caption_words} palavras; ideal < {CAROUSEL_CAPTION_IDEAL_WORDS})."
            )

    first_line = caption.strip().splitlines()[0].strip() if caption.strip() else ""
    if first_line.startswith("#"):
        errors.append("A primeira linha da legenda começa com hashtag (desperdiça a janela de 125 caracteres).")
    if re.match(r"^(oi|olá|bom dia|boa tarde|boa noite)\s+(gente|pessoal|galera)\b", first_line, flags=re.IGNORECASE):
        warnings.append("A primeira linha abre com saudação genérica dentro dos 125 caracteres iniciais.")

    if not caption.strip() and not slides:
        errors.append("Post vazio: informe uma legenda ou ao menos um slide.")
    elif not caption.strip() and slides:
        warnings.append("Nenhuma seção [LEGENDA] ou texto de legenda informado.")

    # 2. Hashtags (teto oficial de 5, legenda + comentários; normaliza NFC para acentos)
    caption_tags = extract_hashtags(caption)
    comment_tags = extract_hashtags(comments)
    all_tags = caption_tags + comment_tags
    total_tags = len(all_tags)
    seen_tags: set[str] = set()
    duplicate_tags: list[str] = []
    unique_tags: list[str] = []
    for tag in all_tags:
        key = tag.lower()
        if key in seen_tags:
            if key not in {d.lower() for d in duplicate_tags}:
                duplicate_tags.append(tag)
        else:
            seen_tags.add(key)
            unique_tags.append(tag)
    if total_tags > MAX_HASHTAGS:
        errors.append(
            f"Excesso de hashtags: {total_tags} encontradas (legenda: {len(caption_tags)}, comentários: {len(comment_tags)}). Teto oficial: {MAX_HASHTAGS}."
        )
    elif total_tags == 0 and caption.strip():
        warnings.append("Nenhuma hashtag encontrada. Recomendado usar 3 a 5 tags hiperespecíficas.")
    if duplicate_tags:
        warnings.append(
            f"Hashtags duplicadas detectadas ({', '.join('#' + t for t in duplicate_tags)}). Use apenas tags únicas."
        )

    # 3. Slides de carrossel
    for idx, slide in enumerate(slides, start=1):
        if isinstance(slide, str):
            lines = [ln.strip() for ln in slide.splitlines() if ln.strip()]
            headline = lines[0] if lines else ""
            body = " ".join(lines[1:]) if len(lines) > 1 else ""
        elif isinstance(slide, dict):
            headline = (slide.get("headline") or "").strip()
            body = (slide.get("body") or "").strip()
        else:
            raise ValueError(f"Slide {idx} deve ser string ou objeto.")

        headline_words = count_words(headline)
        body_words = count_words(body)
        total_words = headline_words + body_words

        slide_status = "ok"
        if idx == 1 and headline_words > 10:
            errors.append(
                f"Capa (Slide 1) com headline longa demais: {headline_words} palavras (meta <= {COVER_MAX_WORDS}; teto rígido 10)."
            )
            slide_status = "error"
        elif idx == 1 and headline_words > COVER_MAX_WORDS:
            warnings.append(
                f"Capa (Slide 1) acima da meta ideal: {headline_words} palavras (meta <= {COVER_MAX_WORDS}; erro bloqueante acima de 10)."
            )
            slide_status = "warning"
        if total_words > SLIDE_HARD_WORDS:
            errors.append(
                f"Slide {idx} denso demais: {total_words} palavras (quebra a regra dos 3s; teto {SLIDE_HARD_WORDS})."
            )
            slide_status = "error"
        elif total_words > SLIDE_RECOMMENDED_WORDS:
            warnings.append(
                f"Slide {idx} acima da faixa recomendada: {total_words} palavras (ideal 10-{SLIDE_RECOMMENDED_WORDS})."
            )
            if slide_status == "ok":
                slide_status = "warning"

        combined_slide = f"{headline} {body}".strip()
        slop_hits.extend(find_ai_slop(combined_slide, f"slide_{idx}"))
        inv = find_invisible_chars(combined_slide)
        if inv:
            invisible_hits.extend({**h, "location": f"slide_{idx}"} for h in inv)

        if "\u2014" in combined_slide or "\u2013" in combined_slide:
            warnings.append(f"Slide {idx} contém travessão (U+2014) ou meia-risca (U+2013). Prefira vírgula, parênteses ou ponto.")

        if PLACEHOLDER_RE.search(combined_slide):
            warnings.append(f"Slide {idx} possui placeholder não preenchido (ex.: {{{{seu dado}}}}).")

        slide_reports.append(
            {
                "slide": idx,
                "headline_words": headline_words,
                "body_words": body_words,
                "total_words": total_words,
                "status": slide_status,
            }
        )

    # 4. AI slop, Unicode invisível, travessões e placeholders na legenda/comentários
    for loc, txt in (("caption", caption), ("comments", comments)):
        if not txt:
            continue
        slop_hits.extend(find_ai_slop(txt, loc))
        inv = find_invisible_chars(txt)
        if inv:
            invisible_hits.extend({**h, "location": loc} for h in inv)
        if "\u2014" in txt or "\u2013" in txt:
            warnings.append(f"{loc} contém travessão (U+2014) ou meia-risca (U+2013). Prefira vírgula, parênteses ou ponto.")
        if PLACEHOLDER_RE.search(txt):
            warnings.append(f"{loc} possui placeholder não preenchido (ex.: {{{{seu dado}}}}).")

    for hit in slop_hits:
        errors.append(f"AI slop em {hit['location']}: {hit['label']} ('{hit['excerpt']}').")

    for hit in invisible_hits:
        errors.append(
            f"Caractere invisível em {hit['location']} (idx {hit['index']}): {hit['codepoint']} ({hit['name']})."
        )

    return {
        "ok": len(errors) == 0,
        "format": post_format,
        "caption": {
            "chars": caption_chars,
            "max_chars": CAPTION_MAX_CHARS,
            "words": caption_words,
            "truncated_at_125": is_truncated,
            "preview_125": preview_125,
        },
        "hashtags": {
            "caption_count": len(caption_tags),
            "comment_count": len(comment_tags),
            "total": total_tags,
            "unique_total": len(unique_tags),
            "duplicates": duplicate_tags,
            "limit": MAX_HASHTAGS,
            "tags": all_tags,
        },
        "slides": slide_reports,
        "ai_slop": slop_hits,
        "invisible_chars": invisible_hits,
        "errors": errors,
        "warnings": warnings,
    }


def render_text(report: dict[str, Any]) -> str:
    lines: list[str] = []
    status = "APROVADO" if report["ok"] else "REPROVADO"
    lines.append(f"STATUS: {status} | Formato: {report['format']}")
    cap = report["caption"]
    lines.append(
        f"LEGENDA: {cap['words']} palavras | {cap['chars']}/{cap['max_chars']} caracteres | "
        f"Truncada em 125: {'sim' if cap['truncated_at_125'] else 'não'}"
    )
    lines.append(f"PRÉVIA 125: \"{cap['preview_125']}\"")
    ht = report["hashtags"]
    lines.append(
        f"HASHTAGS: {ht['total']}/{ht['limit']} (legenda: {ht['caption_count']}, comentários: {ht['comment_count']})"
    )
    if report["slides"]:
        lines.append("SLIDES:")
        for s in report["slides"]:
            lines.append(
                f"  - Slide {s['slide']}: {s['total_words']} palavras "
                f"(headline: {s['headline_words']}, corpo: {s['body_words']}) [{s['status'].upper()}]"
            )
    if report["errors"]:
        lines.append(f"ERROS ({len(report['errors'])}):")
        for e in report["errors"]:
            lines.append(f"  [ERRO] {e}")
    if report["warnings"]:
        lines.append(f"ALERTAS ({len(report['warnings'])}):")
        for w in report["warnings"]:
            lines.append(f"  [ALERTA] {w}")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    epilog = """Exemplos de uso:
  python3 scripts/ig_lint.py post.json
  python3 scripts/ig_lint.py post.txt --json
  python3 scripts/ig_lint.py --input roteiro.json --format json

Esquema JSON esperado:
  {
    "format": "carousel",
    "caption": "5 ajustes no slide 2 para aumentar salvamentos.",
    "comments": "",
    "slides": [
      {"headline": "5 ajustes para dobrar salvamentos", "body": "Guia rápido"},
      {"headline": "Slide 2 é segunda capa", "body": "Use dado ou tensão direta."}
    ]
  }
"""
    parser = argparse.ArgumentParser(
        description="Linter determinístico para posts e carrosséis de Instagram (PT-BR).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=epilog,
    )
    parser.add_argument("file", nargs="?", help="Caminho do arquivo .json ou .txt/.md para validar.")
    parser.add_argument("--input", dest="input_file", help="Alternativa para informar o arquivo de entrada.")
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Formato de saída do relatório (padrão: text).",
    )
    parser.add_argument("--json", action="store_true", help="Atalho para --format json.")
    parser.add_argument("--strict", action="store_true", help="Retorna código 1 também quando houver alertas.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    out_format = "json" if args.json else args.format
    target = args.input_file or args.file
    if not target:
        if out_format == "json":
            print(json.dumps({"ok": False, "error": "Nenhum arquivo de entrada informado."}, ensure_ascii=False, indent=2))
        else:
            parser.print_help()
        return 2

    try:
        data = load_input(target)
        report = lint_post(data)
    except FileNotFoundError:
        msg = f"Arquivo não encontrado: {target}"
        if out_format == "json":
            print(json.dumps({"ok": False, "error": msg}, ensure_ascii=False, indent=2))
        else:
            print(f"Erro: {msg}", file=sys.stderr)
        return 2
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        msg = f"Erro ao ler entrada: {exc}"
        if out_format == "json":
            print(json.dumps({"ok": False, "error": msg}, ensure_ascii=False, indent=2))
        else:
            print(msg, file=sys.stderr)
        return 2
    if args.strict and report["warnings"]:
        report["ok"] = False
    if out_format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render_text(report))
    passed = report["ok"] and (not args.strict or not report["warnings"])
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
