import re

AUTH_RANKS = {
    "ifc": 40, "issued for construction": 40, "addendum": 38, "rfi": 36,
    "bid": 30, "permit": 20, "preliminary": 10, "draft": 5, "superseded": 0
}

def rank_document_authority(filename_or_header: str) -> int:
    norm = re.sub(r"[_\-.]+", " ", filename_or_header.lower())
    best = 15
    for k, r in AUTH_RANKS.items():
        if re.search(rf"\b{re.escape(k)}\b", norm):
            if k == "superseded":
                return 0
            best = max(best, r)
    rev_m = re.search(r"\brev\s*(\d+)\b", norm)
    if rev_m:
        best += int(rev_m.group(1))
    return best

def check_aabb_clashes(boxes: list, tol: float = 0.0002):
    clashes = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            ox = min(a["xmax"], b["xmax"]) - max(a["xmin"], b["xmin"])
            oy = min(a["ymax"], b["ymax"]) - max(a["ymin"], b["ymin"])
            oz = min(a["zmax"], b["zmax"]) - max(a["zmin"], b["zmin"])
            if ox > tol and oy > tol and oz > tol:
                clashes.append((a["id"], b["id"], round(min(ox, oy, oz), 6)))
    return clashes