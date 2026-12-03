"""Transparent lexical matching, deliberately not a hiring prediction."""
import re
import math
from collections import Counter

TOKEN = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9+#.\-]*")
STOP = set('a an the and or to of in for with is are be as on by at from you your we our will have has can this that it not job role experience skills work years using strong ability knowledge good required preferred'.split())
ALIASES = { 'js': 'javascript', 'ts': 'typescript', 'postgres': 'postgresql', 'k8s': 'kubernetes', 'py': 'python', 'csharp': 'c#', 'dotnet': '.net' }

def terms(text: str) -> Counter:
    cleaned = text.lower().replace('asp.net', 'asp.net').replace('.net', 'dotnet')
    tokens = [ALIASES.get(t, t) for raw in TOKEN.findall(cleaned) if (t := raw.strip('.-')) and t not in STOP and (len(t) > 1 or t in {'c','r'}) and not t.isdigit()]
    return Counter(tokens)

def compare(cv: str, job: str) -> dict:
    a,b = terms(cv),terms(job)
    if not a or not b:
        raise ValueError('Both documents must contain meaningful words.')
    # Weighted job coverage. Log scaling reduces keyword repetition effects.
    weights = {word: 1+math.log(count) for word,count in b.items()}
    ordered = sorted(b,key=lambda w:(-weights[w],w))
    matched = [w for w in ordered if w in a]
    missing = [w for w in ordered if w not in a]
    score = round(100 * sum(weights[w] for w in matched)/sum(weights.values()),1)
    return {'score': score, 'matched': matched[:25], 'missing': missing[:25], 'job_terms':len(b), 'matched_terms':len(matched), 'recommendations': [f'If you have relevant experience, describe it with evidence: {w}.' for w in missing[:5]]}
