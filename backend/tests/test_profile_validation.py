import pytest
from pydantic import ValidationError

from app.schemas.profile import ProfileRequest


VALID_PROFILE = {
    "age": 24,
    "gender": "female",
    "activity_level": "moderate",
    "weight_lbs": 150,
    "height_feet": 5,
    "height_inches": 6,
    "goal": "maintain-weight",
    "goal_pace": "balanced",
    "calorie_target": 2000,
    "protein_target": 120,
    "carb_target": 250,
    "fat_target": 65,
}


@pytest.mark.parametrize(
    "field,value",
    [
        ("age", 0),
        ("calorie_target", 0),
    ],
)
def test_profile_rejects_invalid_values(field, value):
    payload = VALID_PROFILE.copy()
    payload[field] = value

    with pytest.raises(ValidationError):
        ProfileRequest.model_validate(payload)
