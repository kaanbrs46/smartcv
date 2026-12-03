"""TF-IDF cosine similarity across a résumé and job description."""
import math
import re
import unicodedata
from collections import Counter

TOKEN = re.compile(r"[^\W_][\w+#.\-]*")
ENGLISH = set("a an the and or to of in for with is are be as on by at from you your we our will have has can this that it not job role experience skills work years using strong ability knowledge good required preferred".split())
TURKISH = set("ve veya ile için bir bu da de çok olarak olan olmak üzere gibi en daha gerekli tercih deneyim tecrübe yıl arıyoruz sahip".split())
ALIASES = {"js": "javascript", "ts": "typescript", "postgres": "postgresql",
           "k8s": "kubernetes", "py": "python", "csharp": "c#", "dotnet": ".net",
           "aspdotnet": "asp.net"}


def terms(text: str, language: str = "auto") -> Counter:
    cleaned = unicodedata.normalize("NFKC", text)
    if language == "tr" or (language == "auto" and re.search(r"[ÇĞİÖŞÜçğıöşü]", cleaned)):
        cleaned = cleaned.translate(str.maketrans({"İ": "i", "I": "ı"}))
    cleaned = cleaned.lower().replace("asp.net", "aspdotnet").replace(".net", "dotnet")
    stop = ENGLISH if language == "en" else TURKISH if language == "tr" else ENGLISH | TURKISH
    words = (raw.strip(".-") for raw in TOKEN.findall(cleaned))
    return Counter(ALIASES.get(word, word) for word in words
                   if word not in stop and not word.isdigit() and (len(word) > 1 or word in {"c", "r"}))


def compare(cv: str, job: str, language: str = "auto") -> dict:
    resume, target = terms(cv, language), terms(job, language)
    if not resume or not target:
        raise ValueError("Both documents must contain meaningful words.")
    vocabulary = resume.keys() | target.keys()
    idf = {word: 1 + math.log(3 / (1 + (word in resume) + (word in target)))
           for word in vocabulary}
    # Binary TF for résumés prevents repeated keywords from improving the score.
    resume_vector = {word: idf[word] for word in resume}
    target_vector = {word: (1 + math.log(count)) * idf[word] for word, count in target.items()}
    ordered = sorted(target, key=lambda word: (-target_vector[word], word))
    matched = [word for word in ordered if word in resume]
    missing = [word for word in ordered if word not in resume]
    product = sum(resume_vector[word] * target_vector[word] for word in matched)
    norm = math.hypot(*resume_vector.values()) * math.hypot(*target_vector.values())
    score = round(100 * min(1, product / norm), 1)
    prefix = "İlgili deneyimin varsa örnekle açıkla" if language == "tr" else "If relevant, describe your experience with evidence"
    return {"score": score, "matched": matched[:25], "missing": missing[:25],
            "job_terms": len(target), "matched_terms": len(matched),
            "recommendations": [f"{prefix}: {word}." for word in missing[:5]]}
