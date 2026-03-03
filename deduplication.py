import pandas as pd
from rapidfuzz import fuzz
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import networkx as nx
import re

# ---------------------------------------------------------
# 1) Sample data
# ---------------------------------------------------------
names = [
    "Siemens AG",
    "Siemens Aktiengesellschaft",
    "Siemens",
    "Volkswagen Group",
    "Volkswagen AG",
    "VW AG",
    "Bayerische Motoren Werke AG",
    "BMW AG",
    "B.M.W."
]

df = pd.DataFrame({"name": names})

# ---------------------------------------------------------
# 2) Abbreviation expansion
# ---------------------------------------------------------
ABBREVIATIONS = {
    "bmw": "bayerische motoren werke",
    "vw": "volkswagen",
    "p&g": "procter and gamble",
    "ge": "general electric"
}

def expand_abbrev(s):
    s_clean = s.lower().replace(".", "").strip()
    for abbr, full in ABBREVIATIONS.items():
        if s_clean.startswith(abbr):
            return full
    return s

# ---------------------------------------------------------
# 3) Normalization
# ---------------------------------------------------------
def normalize(s):
    s = expand_abbrev(s)
    s = s.lower()
    s = re.sub(r"[^\w\s]", "", s)
    s = re.sub(r"\b(ag|gmbh|ltd|inc|co)\b", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

df["norm"] = df["name"].apply(normalize)

# ---------------------------------------------------------
# 4) TF-IDF similarity matrix
# ---------------------------------------------------------
vectorizer = TfidfVectorizer()
tfidf = vectorizer.fit_transform(df["norm"])
tfidf_sim = cosine_similarity(tfidf)

# ---------------------------------------------------------
# 5) Build similarity graph
# ---------------------------------------------------------
G = nx.Graph()
for i in range(len(df)):
    G.add_node(i)

for i in range(len(df)):
    for j in range(i+1, len(df)):
        a = df["norm"][i]
        b = df["norm"][j]

        jw = fuzz.WRatio(a, b) / 100
        token = fuzz.token_set_ratio(a, b) / 100
        tfidf_score = tfidf_sim[i, j]

        combined = 0.4 * jw + 0.4 * token + 0.2 * tfidf_score

        if combined > 0.68:
            G.add_edge(i, j)

# ---------------------------------------------------------
# 6) Extract clusters and assign canonical names
# ---------------------------------------------------------
clusters = list(nx.connected_components(G))
cluster_map = {}
canonical_names = {}

for cluster in clusters:
    members = df.loc[list(cluster), "name"].tolist()
    norm_members = df.loc[list(cluster), "norm"].tolist()

    canonical = members[norm_members.index(max(norm_members, key=len))]

    for idx in cluster:
        cluster_map[idx] = canonical

    canonical_names[canonical] = members

# ---------------------------------------------------------
# 7) Rewrite dataset
# ---------------------------------------------------------
df["canonical_name"] = df.index.map(cluster_map)

print("\nClusters and aliases:\n")
for canonical, aliases in canonical_names.items():
    print(f"Canonical: {canonical}")
    print(f"Aliases: {aliases}\n")

print("\nRewritten dataset:\n")
print(df[["name", "canonical_name"]])
