def generate_report(
    score,
    status,
    matches,
    kmp_result,
    rk_result
):

    report = ""
    report += "=" * 60 + "\n"
    report += "PLAGIARISM DETECTION REPORT\n"
    report += "=" * 60 + "\n\n"

    report += f"Similarity Score : {score}%\n"
    report += f"Status           : {status}\n"
    report += f"Matched Content  : {len(matches)}\n\n"

    report += "MATCHED SENTENCES\n"
    report += "-" * 60 + "\n"

    if matches:

        for i, sentence in enumerate(matches, start=1):
            report += f"{i}. {sentence}\n"

    else:
        report += "No exact matches found.\n"

    report += "\n"

    report += "ALGORITHM RESULTS\n"
    report += "-" * 60 + "\n"

    report += f"KMP Matches Found        : {len(kmp_result)}\n"
    report += f"Rabin-Karp Matches Found : {len(rk_result)}\n"

    report += f"KMP Positions            : {kmp_result}\n"
    report += f"Rabin-Karp Positions     : {rk_result}\n"

    return report