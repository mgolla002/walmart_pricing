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

def test_christmas_offer_items():
    items = load_items()
    expected = {"1001": 44.99, "1002": 69.99, "1003": 249.00}
    for item_id, offer in expected.items():
        assert items[item_id]["offer_price"] == offer
    # Items outside the offer stay at regular price.
    assert items["1004"]["offer_price"] is None
    assert items["1005"]["offer_price"] is None