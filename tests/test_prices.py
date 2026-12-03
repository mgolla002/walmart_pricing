from pricing.main import app, load_items


def test_item_exists():
    r = app.test_client().get("/items/1001")
    assert r.status_code == 200


def test_unknown_item():
    assert app.test_client().get("/items/9999").status_code == 404


def test_offer_rules():
    # Any offer must be positive and lower than the regular price.
    for item_id, data in load_items().items():
        offer = data["offer_price"]
        if offer is not None:
            assert 0 < offer < data["price"], f"bad offer for {item_id}"