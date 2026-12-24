# Required Notice: Copyright (c) 2026 Alex-BRZK (https://github.com/Alex-BRZK/Bingo_Quiz_Arena)
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path
from typing import Any

EXPECTED_COLUMNS = frozenset(
    {"id_question", "categorie", "difficulte", "question", "reponse"}
)
MULTI_SPACE_RE = re.compile(r"\s{2,}")


def clean_text(value: str | None) -> str:
    """Nettoie les espaces superflus et uniformise les espaces multiples."""
    if not value:
        return ""
    return MULTI_SPACE_RE.sub(" ", value.strip())


def parse_row(
    row: dict[str, str],
    line_number: int,
    seen_ids: set[int],
    seen_questions: set[tuple[str, int, str]],
) -> tuple[str, str, dict[str, Any]] | None:
    """Valide, déduplique et formate une ligne CSV pour la structure groupée."""
    raw_id = clean_text(row.get("id_question"))
    category = clean_text(row.get("categorie"))
    raw_difficulty = clean_text(row.get("difficulte"))
    question = clean_text(row.get("question"))
    answer = clean_text(row.get("reponse"))

    # Ignore les lignes entièrement vides éventuelles en fin de fichier
    if not any((raw_id, category, raw_difficulty, question, answer)):
        return None

    if not category or not question or not answer:
        raise ValueError(
            f"Ligne {line_number} : 'categorie', 'question' et 'reponse' sont obligatoires."
        )

    try:
        question_id = int(raw_id)
    except ValueError as exc:
        raise ValueError(
            f"Ligne {line_number} : 'id_question' doit être un entier (reçu : '{raw_id}')."
        ) from exc

    if question_id in seen_ids:
        raise ValueError(
            f"Ligne {line_number} : doublon sur 'id_question' ({question_id})."
        )
    seen_ids.add(question_id)

    try:
        difficulty = int(raw_difficulty)
    except ValueError as exc:
        raise ValueError(
            f"Ligne {line_number} : 'difficulte' doit être un entier (reçu : '{raw_difficulty}')."
        ) from exc

    if difficulty not in (1, 2, 3):
        raise ValueError(
            f"Ligne {line_number} : 'difficulte' doit valoir 1, 2 ou 3 (reçu : {difficulty})."
        )

    # Évite les questions en double au sein d'une même catégorie et difficulté
    dedup_key = (category.casefold(), difficulty, question.casefold())
    if dedup_key in seen_questions:
        return None
    seen_questions.add(dedup_key)

    entry: dict[str, Any] = {
        "id": question_id,
        "q": question,
        "a": answer,
    }
    return category, str(difficulty), entry


def build_grouped_index(
    rows: list[tuple[str, str, dict[str, Any]]]
) -> dict[str, dict[str, list[dict[str, Any]]]]:
    """Construit l'index trié par catégorie puis par difficulté."""
    grouped: dict[str, dict[str, list[dict[str, Any]]]] = {}

    for category, difficulty, entry in rows:
        cat_bucket = grouped.setdefault(category, {})
        diff_bucket = cat_bucket.setdefault(difficulty, [])
        diff_bucket.append(entry)

    # Trie les catégories et les niveaux (1, 2, 3) pour un rendu déterministe
    ordered: dict[str, dict[str, list[dict[str, Any]]]] = {}
    for category in sorted(grouped.keys(), key=lambda s: s.casefold()):
        levels = grouped[category]
        ordered[category] = {
            lvl: levels[lvl] for lvl in sorted(levels.keys(), key=int)
        }

    return ordered


def convert_csv_to_json(
    input_path: Path,
    output_path: Path,
    delimiter: str = ",",
    pretty: bool = False,
) -> tuple[int, int]:
    """Convertit un CSV en JSON groupé par catégorie et difficulté."""
    if not input_path.is_file():
        raise FileNotFoundError(f"Fichier CSV introuvable : {input_path}")

    seen_ids: set[int] = set()
    seen_questions: set[tuple[str, int, str]] = set()
    parsed_rows: list[tuple[str, str, dict[str, Any]]] = []
    total_input_rows = 0

    with input_path.open("r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file, delimiter=delimiter)
        if not reader.fieldnames:
            raise ValueError("Le fichier CSV est vide ou ne contient pas d'en-têtes.")

        headers = {clean_text(h) for h in reader.fieldnames if h is not None}
        missing = EXPECTED_COLUMNS - headers
        if missing:
            raise ValueError(
                f"Colonnes manquantes dans le CSV : {sorted(missing)}"
            )

        for line_number, row in enumerate(reader, start=2):
            total_input_rows += 1
            parsed = parse_row(row, line_number, seen_ids, seen_questions)
            if parsed is not None:
                parsed_rows.append(parsed)

    grouped_data = build_grouped_index(parsed_rows)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as json_file:
        if pretty:
            json.dump(grouped_data, json_file, ensure_ascii=False, indent=2)
        else:
            json.dump(grouped_data, json_file, ensure_ascii=False, separators=(",", ":"))
        json_file.write("\n")

    return len(parsed_rows), total_input_rows


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convertit un fichier CSV de questions en JSON indexé par catégorie et difficulté."
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("questions.csv"),
        help="Chemin du fichier CSV source (défaut : questions.csv)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("questions.json"),
        help="Chemin du fichier JSON généré (défaut : questions.json)",
    )
    parser.add_argument(
        "--delimiter",
        type=str,
        default=",",
        help="Séparateur de champs CSV (défaut : ',')",
    )
    parser.add_argument(
        "--pretty",
        action="store_true",
        help="Formate le JSON avec indentation (plus lisible, fichier plus lourd)",
    )
    args = parser.parse_args()

    kept, total = convert_csv_to_json(
        input_path=args.input,
        output_path=args.output,
        delimiter=args.delimiter,
        pretty=args.pretty,
    )
    print(f"Export terminé : {kept} question(s) retenue(s) sur {total} ligne(s) lue(s) -> {args.output}")


if __name__ == "__main__":
    main()