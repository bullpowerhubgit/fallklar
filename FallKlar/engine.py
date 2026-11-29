import re


def validate_rules(rules):
    if not isinstance(rules, list) or not 1 <= len(rules) <= 30:
        raise ValueError("Eine Liste mit 1 bis 30 Regeln wird benötigt")
    names = set()
    for rule in rules:
        if not isinstance(rule, dict) or set(rule) != {"name", "keywords"}:
            raise ValueError("Jede Regel benötigt genau name und keywords")
        name = rule["name"]
        if not isinstance(name, str) or not name.strip() or len(name) > 120 or name in names:
            raise ValueError("Regelnamen müssen eindeutig, nicht leer und höchstens 120 Zeichen lang sein")
        names.add(name)
        words = rule["keywords"]
        if not isinstance(words, list) or not 1 <= len(words) <= 15:
            raise ValueError("Pro Regel werden 1 bis 15 Suchbegriffe benötigt")
        if any(not isinstance(w, str) or not w.strip() or len(w) > 120 for w in words):
            raise ValueError("Suchbegriffe müssen nicht leer und höchstens 120 Zeichen lang sein")
    return rules


def analyze(documents, rules):
    validate_rules(rules)
    results = []
    for rule in rules:
        matches = []
        for document in documents:
            for page in document["pages"]:
                text = page["text"]
                for keyword in rule["keywords"]:
                    parts = re.split(r"\s+", keyword.strip())
                    pattern = r"(?<!\w)" + r"\s+".join(re.escape(p) for p in parts) + r"(?!\w)"
                    found = re.search(pattern, text, re.IGNORECASE)
                    if found:
                        matches.append(
                            {
                                "document": document["name"],
                                "document_id": document["id"],
                                "page": page["page"],
                                "keyword": keyword,
                                "excerpt": text[max(0, found.start() - 100) : min(len(text), found.end() + 180)],
                            }
                        )
        results.append({"name": rule["name"], "matches": matches})
    return results
