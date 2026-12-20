import re
import pandas as pd

df = pd.read_excel("VC patents.xlsx")  # columns: number, title, abstract, claim1

categories = {
    "Intra prediction": r"intra[- ]?(frame )?predict|intra mode|directional mode",
    "Inter prediction": r"inter[- ]?(frame )?predict|motion (vector|compensation|estimation)|reference (frame|picture)",
    "Transform/Quantization": r"transform|quantiz|DCT|discrete cosine",
    "Entropy coding": r"entropy cod|CABAC|CAVLC|arithmetic cod|huffman",
    "In-loop filter": r"deblock|loop filter|sample adaptive offset|\bSAO\b|\bALF\b",
    "Rate control": r"rate control|bit ?rate|bit allocation",
    "Bitstream/Syntax": r"bitstream|NAL unit|slice header|syntax element|parameter set",
}

weights = {"TI": 3, "CLMS": 2, "AB": 1}

def classify(row):
    scores = {}
    for cat, pattern in categories.items():
        score = 0
        for field, w in weights.items():
            text = str(row[field])
            score += w * len(re.findall(pattern, text, flags=re.I))
        scores[cat] = score
    best = max(scores, key=scores.get)
    top = sorted(scores.values(), reverse=True)
    if top[0] == 0 or (len(top) > 1 and top[0] == top[1]):
        return "Needs review"
    return best

df["category"] = df.apply(classify, axis=1)
df.to_excel("classified.xlsx", index=False)
print(df["category"].value_counts())