#!/usr/bin/env python3
"""Generate or verify references.bib (67 entries) from README.md while preserving all 43 legacy citation keys."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
AUTHOR = "Ye, Fred Y."

# Exact mapping from existing 43 citations in references.bib (key -> (entry_type, match_doi, match_title_prefix))
LEGACY_KEY_MAP: list[tuple[str, str, str, str]] = [
    ("Ye2026_Mono_01", "book", "10.5281/zenodo.23886305", "Dr. Ye's Collected Representative Works"),
    ("Ye2026_Mono_02", "book", "10.5281/zenodo.22060151", "Spectral-Geometric Program of the Riemann"),
    ("Ye2026_Mono_03", "book", "10.5281/zenodo.22770350", "Spectral-Flow and Geometric-Closure Framework for Hodge"),
    ("Ye2026_Mono_04", "book", "10.5281/zenodo.23675225", "Vortex Field Theory"),
    ("Ye2026_Mono_05", "book", "10.5281/zenodo.23675315", "Scalar-Vector-Spinor Effective Field Theory: A 5D"),
    ("Ye2026_Math_06", "article", "10.5281/zenodo.19764503", "Reversal Dual Calculus"),
    ("Ye2026_Math_07", "article", "10.5281/zenodo.20944516", "Spectral Flow and Categorified Index"),
    ("Ye2026_Math_08", "article", "10.5281/zenodo.20944785", "From Prime Circles to Fargues-Fontaine Curves"),
    ("Ye2026_Math_09", "article", "10.5281/zenodo.20945167", "Arithmetic Dirac Packets"),
    ("Ye2026_Math_10", "article", "10.5281/zenodo.20997606", "Operator Traces, Prime-Power Weights"),
    ("Ye2026_Math_11", "article", "10.5281/zenodo.20998327", "Uniform Convergence of Regularized Determinants"),
    ("Ye2026_Math_12", "article", "10.5281/zenodo.20998512", "Screw Functions, de Branges Spaces"),
    ("Ye2026_Math_13", "article", "10.5281/zenodo.21032614", "Spectral-Geometric Approaches to RH and GRH"),
    ("Ye2026_Math_14", "article", "10.5281/zenodo.21316732", "A Spectral-Geometric Program of Birch"),
    ("Ye2026_Math_15", "article", "10.5281/zenodo.23126332", "Spectral Paradigm of Analytic Number Theory"),
    ("Ye2026_Math_16", "article", "10.5281/zenodo.23886960", "Quantitative Ground State Closure"),
    ("Ye2026_Math_17", "article", "10.5281/zenodo.23887241", "Two Decisive Closure Theorems"),
    ("Ye2026_Math_18", "article", "10.5281/zenodo.23887551", "Four Gate Certification"),
    ("Ye2026_Phys_19", "article", "10.5281/zenodo.19764139", "TimeKK"),
    ("Ye2026_Phys_20", "article", "10.5281/zenodo.19772394", "A Unified Operational Framework for Wave"),
    ("Ye2026_Phys_21", "article", "10.5281/zenodo.19855576", "A Minimal Scalar-Vector-Spinor"),
    ("Ye2026_Phys_22", "article", "10.5281/zenodo.19949736", "A 5D Scalar-Vector-Spinor Effective Field Theory in Cl(2,3)"),
    ("Ye2026_Phys_23", "article", "10.5281/zenodo.19981083", "Metaplectic Holography and Gauge Embedding"),
    ("Ye2026_Phys_24", "article", "10.5281/zenodo.22017051", "Theory of Heterocrystals: Unit-Cell Rupture"),
    ("Ye2026_Phys_25", "article", "10.5281/zenodo.22017089", "Heterocrystalline chimeric technology: topology-gated"),
    ("Ye2026_Phys_26", "dataset", "10.5281/zenodo.21702944", "Dataset: Theory of heterocrystals"),
    ("Ye2026_Phys_27", "dataset", "10.5281/zenodo.21778647", "Dataset: Heterocrystalline chimeric technology"),
    ("Ye2026_Phys_28", "dataset", "10.5281/zenodo.23575685", "Heterocrystalline chimeric technology -- completed dataset"),
    ("Ye2026_Biom_29", "article", "10.5281/zenodo.20089673", "OCT4-MHC Tight Linkage"),
    ("Ye2026_Biom_30", "article", "10.5281/zenodo.22018570", "Multilayer h-Backbones Identify KLRB1"),
    ("Ye2026_Biom_31", "article", "10.5281/zenodo.22057218", "Multiscale h-Foci and CNS-Gated Reversal"),
    ("Ye2026_Biom_32", "article", "10.5281/zenodo.22147096", "Spiro-Terpenoid Privileged Scaffolds: An Auditable"),
    ("Ye2026_Biom_33", "article", "10.5281/zenodo.22770001", "Comparator-Dependent Druggability and Safety"),
    ("Ye2026_Biom_34", "dataset", "10.5281/zenodo.21464228", "Dataset: Multilayer h-Backbones"),
    ("Ye2026_Biom_35", "dataset", "10.5281/zenodo.21493971", "Dataset: Multiscale h-Foci"),
    ("Ye2026_Biom_36", "dataset", "10.5281/zenodo.21888841", "Dataset: Spiro-Terpenoid Privileged Scaffolds"),
    ("Ye2026_Biom_37", "dataset", "10.5281/zenodo.21970731", "Dataset: Comparator-Dependent Druggability"),
    ("Ye2026_Econ_38", "article", "10.2139/ssrn.6697998", "Market-Driven Growth with Knowledge and Capital"),
    ("Ye2026_Econ_39", "article", "10.2139/ssrn.6703820", "Probing the Efficiency-Equity-Innovation Trilemma"),
    ("Ye2026_Econ_40", "article", "10.2139/ssrn.6709739", "Knowledge-Driven Endogenous Growth"),
    ("Ye2026_Econ_41", "article", "10.2139/ssrn.7473120", "Knowledge and Capital as Co-evolving Productive Stocks"),
    ("Ye2026_Econ_42", "article", "10.2139/ssrn.7473121", "Creative Destruction and Open-Market Reversals"),
    ("Ye2026_Econ_43", "article", "10.2139/ssrn.6755681", "AI Philosophy from Triad Philosophy"),
]


def escape_latex(text: str) -> str:
    out = text.replace("TimeKK_Zenodo", r"TimeKK\_Zenodo")
    out = out.replace("L²", "$L^{2}$")
    # Protect any remaining bare underscores in text
    out = re.sub(r"(?<!\\)_", r"\_", out)
    out = out.replace("&", r"\&")
    return out


def parse_scholarly_entries(readme_text: str) -> list[dict[str, str]]:
    entries: list[dict[str, str]] = [
        {
            "section": "Collected",
            "date": "2026-11-01",
            "tag": "Collected",
            "title": "Dr. Ye's Collected Representative Works (Total 12 Vols.)",
            "doi": "10.5281/zenodo.23886305",
            "url": "https://zenodo.org/records/23886305",
            "isbn": "",
        }
    ]
    current_sec = ""
    for line in readme_text.splitlines():
        if line.startswith("## "):
            current_sec = line
        elif line.startswith("|") and not line.startswith("| :---") and not line.startswith("| Date"):
            parts = [p.strip() for p in line.strip("|").split("|")]
            if len(parts) < 3 or not re.match(r"^\d{4}-\d{2}-\d{2}$", parts[0]):
                continue
            tag = re.sub(r"`([^`]+)`", r"\1", parts[1]).strip()
            if tag == "Music" or "AI-Music" in current_sec:
                continue
            title = re.sub(r"\*\*([^*]+)\*\*", r"\1", parts[2]).strip()
            id_col = parts[3] if len(parts) >= 4 else ""
            doi_m = re.search(r"10\.5281/zenodo\.\d+|10\.2139/ssrn\.\d+|10\.1007/[0-9-]+", id_col)
            doi = doi_m.group(0) if doi_m else ""
            urls = re.findall(r"\((https?://[^)\s]+)\)", id_col)
            url = next((u for u in urls if "img.shields.io" not in u and "badge" not in u), "")
            isbn_raw = ""
            m_badge = re.search(r"ISBN[-_](97[89](?:--?[0-9]+)+?)-[0-9A-Fa-f]{6}\.svg", id_col)
            if m_badge:
                isbn_raw = re.sub(r"-+", "-", m_badge.group(1))
            else:
                m_q = re.search(r"search\?q=(97[89][0-9]{10})", id_col)
                if m_q:
                    isbn_raw = m_q.group(1)
            isbn_m_val = isbn_raw
            entries.append({
                "section": current_sec,
                "date": parts[0],
                "tag": tag,
                "title": title,
                "doi": doi,
                "url": url,
                "isbn": isbn_m_val,
            })
    return entries


def build_bibtex(readme_text: str) -> tuple[str, int]:
    rows = parse_scholarly_entries(readme_text)
    used_legacy: set[str] = set()
    assigned: list[tuple[str, str, dict[str, str]]] = []
    next_new_idx = 44

    for row in rows:
        legacy_match = None
        for key, etype, m_doi, m_prefix in LEGACY_KEY_MAP:
            if key in used_legacy:
                continue
            if m_doi and row["doi"].lower() == m_doi.lower():
                if row["title"].lower().startswith(m_prefix.lower()):
                    legacy_match = (key, etype)
                    break
        if legacy_match:
            used_legacy.add(legacy_match[0])
            assigned.append((legacy_match[0], legacy_match[1], row))
        else:
            is_mono = "1. Key Academic Monographs" in row["section"]
            etype = "book" if is_mono else "misc"
            yr = row["date"][:4]
            cat = "Mono" if is_mono else ("Lean" if row["tag"] == "Lean" else "Misc")
            key = f"Ye{yr}_{cat}_{next_new_idx:02d}"
            next_new_idx += 1
            assigned.append((key, etype, row))

    if len(used_legacy) != 43:
        missing = sorted({k for k, *_ in LEGACY_KEY_MAP} - used_legacy)
        raise RuntimeError(f"Expected all 43 legacy citation keys preserved, missing: {missing}")

    # Deterministic output order: legacy 01..43 followed by 44..67
    legacy_order = {k: i for i, (k, *_rest) in enumerate(LEGACY_KEY_MAP)}
    assigned.sort(key=lambda item: (0, legacy_order[item[0]]) if item[0] in legacy_order else (1, int(item[0].rsplit("_", 1)[-1])))

    chunks: list[str] = []
    for key, etype, row in assigned:
        yr, mo, _dy = row["date"].split("-")
        fields = [
            f"  author = {{{AUTHOR}}}",
            f"  title = {{{escape_latex(row['title'])}}}",
            f"  year = {{{yr}}}",
            f"  month = {{{mo}}}",
            f"  date = {{{row['date']}}}",
        ]
        if row["isbn"]:
            fields.append(f"  isbn = {{{row['isbn']}}}")
        if row["doi"]:
            fields.append(f"  doi = {{{row['doi']}}}")
        if row["url"]:
            fields.append(f"  url = {{{row['url']}}}")
        if row["tag"] == "Lean":
            fields.append("  note = {Lean 4 formal verification companion package}")
        elif row["tag"] == "Dataset":
            fields.append("  note = {Research dataset}")
        chunks.append(f"@{etype}{{{key},\n" + ",\n".join(fields) + "\n}\n")

    return "\n".join(chunks), len(assigned)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Generate or check references.bib from README.md")
    ap.add_argument("--check", action="store_true", help="Verify references.bib matches README.md without modifying")
    args = ap.parse_args(argv)

    readme_txt = (ROOT / "README.md").read_text(encoding="utf-8")
    bib_txt, count = build_bibtex(readme_txt)
    bib_path = ROOT / "references.bib"

    if args.check:
        if not bib_path.exists():
            print("FAIL: references.bib does not exist")
            return 1
        current = bib_path.read_text(encoding="utf-8")
        if current != bib_txt:
            print("FAIL: references.bib is out of sync with README.md; run python3 build_references.py")
            return 1
        print(f"PASS: references.bib verified in sync with README.md ({count} entries, all 43 legacy keys preserved)")
        return 0

    bib_path.write_bytes(bib_txt.encode("utf-8"))
    print(f"Wrote {bib_path} ({count} BibTeX entries, 43 legacy keys preserved)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
