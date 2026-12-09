GLOSSARY = {
    "prior": "A probability assigned before observing new evidence.",
    "posterior": "An updated probability after observing evidence.",
    "normalization": "Scaling probability weights so they add up to 1.",
}


def lookup_term(term):
    key = term.strip().lower()
    definition = GLOSSARY.get(key)

    if definition is None:
        return {"error": f"'{term}' was not found in the AIE111 glossary."}

    return {"term": key, "definition": definition}