import re
from collections import Counter
text = '''La cybersécurité est un enjeu stratégique. Les attaques augmentent et obligent à prioriser. 
Le machine learning aide à détecter les comportements inhabituels mais doit être combiné à l'expertise humaine. 
Réduire le temps de détection améliore la réponse aux incidents.'''
STOP = set(["le","la","les","un","une","des","de","du","au","aux","et","ou","a","à","est","sont",
            "en","dans","pour","par","sur","avec","sans","ce","ces","cette","qui","que","dont",
            "ne","pas","plus","moins","d","l","se","son","sa","ses","leurs","leur","mais","ou",
            "comme","si","on","il","elle","ils","elles"])
sentences = re.split(r'(?<=[.!?])\s+', text.strip())
words = [re.findall(r'\w+', s.lower()) for s in sentences]
freq = Counter([w for sent in words for w in sent if w not in STOP and len(w)>2])
scores = [(sum(freq.get(w,0) for w in sent)/(len(sent)+1e-9), i) for i, sent in enumerate(words)]
top_idx = [i for _,i in sorted(scores, reverse=True)[:max(1, len(sentences)//3)]]
summary = " ".join([sentences[i] for i in sorted(top_idx)])
open("outputs/summary.txt","w").write(summary)
print("✅ Résumé -> outputs/summary.txt")