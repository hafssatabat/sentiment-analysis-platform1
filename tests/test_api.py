from api.main import health, history, predict


def test_health():
    assert health() == {"status": "ko"}


def test_predict():
    resultat = predict({"text": "Produit excellent"})
    assert resultat["label"] in ["negative", "neutral", "positive"]
    assert 0 <= resultat["score"] <= 1


def test_history():
    assert history() == {"items": []}
