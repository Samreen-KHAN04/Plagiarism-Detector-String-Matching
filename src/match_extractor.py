def get_matching_sentences(original, submitted):

    matches = []

    original_sentences = [
        s.strip()
        for s in original.split(".")
        if len(s.strip()) > 5
    ]

    for sentence in original_sentences:

        if sentence.lower() in submitted.lower():
            matches.append(sentence)

    return matches