from src.file_handler import read_file
from src.preprocess import clean_text
from src.kmp import kmp_search
from src.rabin_karp import rabin_karp
from src.similarity import similarity_percentage
from src.report_generator import generate_report

ORIGINAL = "documents/original.txt"
SUBMITTED = "documents/submitted.txt"


def get_matching_sentences(original, submitted):

    matches = []

    original_sentences = original.split(".")

    for sentence in original_sentences:

        sentence = sentence.strip()

        if len(sentence) < 10:
            continue

        if sentence.lower() in submitted.lower():
            matches.append(sentence)

    return matches


def main():

    original_text = read_file(ORIGINAL)
    submitted_text = read_file(SUBMITTED)

    original_clean = clean_text(original_text)
    submitted_clean = clean_text(submitted_text)

    score = similarity_percentage(
        original_clean,
        submitted_clean
    )

    sample_pattern = "data structures"

    kmp_result = kmp_search(
        submitted_clean,
        sample_pattern
    )

    rk_result = rabin_karp(
        submitted_clean,
        sample_pattern
    )

    matches = get_matching_sentences(
        original_text,
        submitted_text
    )

    report = generate_report(
        score,
        matches
    )

    with open(
        "outputs/report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(report)

    print(report)

    print("\nKMP Positions:", kmp_result)
    print("Rabin-Karp Positions:", rk_result)


if __name__ == "__main__":
    main()