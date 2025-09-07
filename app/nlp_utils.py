import spacy
from collections import Counter
from typing import List

# load spaCy model once
try:
  nlp = spacy.load("en_core_web_sm")
except Exception as e:
  # If model isn't installed, provide a clear error; Dockerfile installs it.
  raise RuntimeError("spaCy model 'en_core_web_sm' not found. Run: python -m spacy download en_core_web_sm") from e

def top_n_nouns(text: str, n: int = 3) -> List[str]:
  """
  Return top-n most frequent nouns (by lemma) from the text.
  Lowercases and returns strings.
  """
  if not text or not text.strip():
      return []

  doc = nlp(text)
  nouns = []
  for token in doc:
      # Consider NOUN and PROPN
      if token.pos_ in ("NOUN", "PROPN"):
          # use lemma to merge plural/singular
          lemma = token.lemma_.lower().strip()
          if lemma:
              nouns.append(lemma)
  if not nouns:
      return []
  counts = Counter(nouns)
  top = [word for word, _ in counts.most_common(n)]
  return top
