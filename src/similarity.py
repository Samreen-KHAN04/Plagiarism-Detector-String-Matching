from difflib import SequenceMatcher


def similarity_percentage(text1, text2):

    score = SequenceMatcher(
        None,
        text1,
        text2
    ).ratio()

    return round(score * 100, 2)