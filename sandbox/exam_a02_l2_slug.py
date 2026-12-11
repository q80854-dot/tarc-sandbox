def slugify(text: str) -> str:
    out = []
    sep = False
    for c in text.lower():
        if c.isalnum():
            if sep and out:
                out.append("-")
            sep = False
            out.append(c)
        else:
            sep = True
    return "".join(out)
