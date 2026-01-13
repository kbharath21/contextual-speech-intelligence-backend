def extract_anchors(context: list[str]) -> list[str]:
    """
    Takes a context (list of texts) and returns anchors.
    For now, each text is treated as an anchor.
    """
    anchors = []

    for text in context:
        clean_text = text.strip()
        if clean_text:
            anchors.append(clean_text)

    return anchors
