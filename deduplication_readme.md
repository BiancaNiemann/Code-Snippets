# Company Name Deduplication (Beginner Friendly)

This project shows how to deduplicate company names that come from different sources and may be written in different ways. For example:

- “BMW AG”
- “B.M.W.”
- “Bayerische Motoren Werke AG”

All refer to the same company, but a computer won’t know that unless we clean and compare them properly.

This script uses Python, string similarity, and graph clustering to automatically group similar company names and assign a canonical name to each group.

---

## What this script does

1. Takes a list of messy company names.
2. Cleans and normalizes them (lowercase, remove punctuation, etc.).
3. Expands abbreviations (BMW → Bayerische Motoren Werke).
4. Calculates similarity between every pair of names.
5. Groups names that are similar enough.
6. Picks one “canonical” name for each group.
7. Rewrites the dataset so every company has a clean, unified name.

This is the same type of logic used in real‑world data engineering and ESG data cleaning.

---

## Requirements

Install these Python packages:

```bash
pip install pandas rapidfuzz scikit-learn networkx
```

---

## How the script works (explained simply)

### 1. Import libraries

- `pandas` handles tables.
- `rapidfuzz` calculates string similarity.
- `sklearn` creates TF‑IDF vectors.
- `networkx` builds clusters.
- `re` cleans text.

### 2. Define the raw company names

This is the messy input we want to clean.

### 3. Create a DataFrame

Puts the names into a table so we can work with them easily.

### 4. Abbreviation expansion

Some companies are known by abbreviations.  
We expand them so similarity scores work better.

### 5. Normalize the names

This makes names comparable by:

- lowercasing
- removing punctuation
- removing legal suffixes (AG, GmbH, etc.)
- cleaning extra spaces

### 6. TF‑IDF similarity

TF‑IDF turns each name into a vector so we can measure similarity between them.

### 7. Build a similarity graph

Each company name becomes a node in a graph.  
If two names are similar enough, we connect them with an edge.  
Connected names form a cluster.

### 8. Extract clusters and pick canonical names

Each connected component is a group of similar names.  
We choose the longest normalized name as the canonical one.

### 9. Rewrite the dataset

This replaces each messy name with its canonical version.

### 10. Print results

The script prints:

- each cluster
- all aliases
- the cleaned dataset

---

## Example Output

```
Canonical: Siemens Aktiengesellschaft
Aliases: ['Siemens AG', 'Siemens Aktiengesellschaft', 'Siemens']

Canonical: Volkswagen Group
Aliases: ['Volkswagen Group', 'Volkswagen AG', 'VW AG']

Canonical: Bayerische Motoren Werke AG
Aliases: ['Bayerische Motoren Werke AG', 'BMW AG', 'B.M.W.']
```

---

## Summary

This script teaches:

- how to clean messy text data
- how to compare strings using multiple similarity metrics
- how to cluster similar items
- how to assign canonical names
- how to rewrite a dataset with clean, unified entities

It’s a practical introduction to entity resolution, a core skill in data engineering and ESG data processing.
