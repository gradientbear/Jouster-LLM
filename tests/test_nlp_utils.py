from app.nlp_utils import top_n_nouns

def test_top_n_nouns_basic():
    text = "Alice and Bob went to the market. The market had apples, apples and more apples. Bob liked apples."
    top = top_n_nouns(text, n=3)
    # apples should be first, market and bob/alice next depending on spaCy tagging
    assert "apple" in top or "apples" in top or "market" in top

def test_top_n_nouns_empty():
    assert top_n_nouns("", n=3) == []
    assert top_n_nouns("     ", n=3) == []
