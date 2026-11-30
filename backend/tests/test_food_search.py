import pytest

from app.services.food_search import display_food_name, rank_search_result
from app.services import fdc


def score(description, query):
    return rank_search_result({"description": description}, query)


@pytest.mark.parametrize("query,plain,processed", [
    ("chicken breast cooked", "Chicken, broilers or fryers, breast, meat only, cooked, roasted", "Chicken breast tenders, breaded, cooked, microwaved"),
    ("tomato", "Tomatoes, raw", "Tomato sauce"),
])
def test_plain_food_outranks_unrequested_processing(query, plain, processed):
    assert score(plain, query) > score(processed, query)


@pytest.mark.parametrize("query,description", [
    ("rice cooked", "Rice, raw"),
    ("ham", "Hamburger, cooked"),
])
def test_explicit_preferences_and_food_identity_are_not_silently_changed(query, description):
    assert score(description, query) is None


@pytest.mark.parametrize("query,description", [
    ("chicken breast skinless cooked", "Chicken, breast, meat only, cooked, roasted"),
])
def test_requested_methods_forms_and_synonyms_are_supported(query, description):
    assert score(description, query) is not None


def test_readable_names_preserve_differences_and_original_record():
    description = "Chicken, broilers or fryers, breast, meat only, cooked, roasted"
    result = fdc._result({"fdcId": 123, "description": description, "dataType": "SR Legacy"})
    assert result.display_name == "Roasted chicken breast · Meat only"
    assert result.description == description
    assert result.fdc_id == 123
    assert display_food_name("Brand X BBQ Chicken", branded=True) == "Brand X BBQ Chicken"
    assert "Meat and skin" in display_food_name("Chicken, breast, meat and skin, cooked")
    assert "Breaded" in display_food_name("Chicken breast tenders, breaded, cooked")
    assert "brown rice" in display_food_name("Rice, brown, long-grain, cooked")


def test_search_applies_semantic_ranking_before_top_ten_cutoff(monkeypatch):
    processed = [{"fdcId": index, "description": "Chicken breast tenders, breaded, cooked"} for index in range(12)]
    plain = {"fdcId": 999, "description": "Chicken, breast, meat only, cooked, roasted"}
    monkeypatch.setattr(fdc, "_request", lambda *args: {"foods": processed + [plain]})
    results, _ = fdc.search_foods("chicken breast cooked")
    assert results[0].fdc_id == 999
    assert len(results) == 10
