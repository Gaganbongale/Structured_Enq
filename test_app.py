from app import assign_category

def test_luxury():
    assert assign_category(6000) == "Luxury"

def test_premium():
    assert assign_category(4000) == "Premium"

def test_standard():
    assert assign_category(2500) == "Standard"

def test_economy():
    assert assign_category(1500) == "Economy"
