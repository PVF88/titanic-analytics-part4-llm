from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field, ValidationError


class UrgencyLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class Category(str, Enum):
    BILLING = "Billing"
    TECHNICAL = "Technical"
    ACCOUNT = "Account"
    FEATURE_REQUEST = "Feature Request"
    GENERAL = "General"


class TicketExtraction(BaseModel):
    ticket_id: str = Field(
        ..., description="Unique identifier for the support record."
    )
    category: Category = Field(
        ..., description="Standardized department category."
    )
    urgency: UrgencyLevel = Field(
        ..., description="Assessed urgency level of the request."
    )
    sentiment: str = Field(
        ...,
        description="Customer sentiment (e.g., Frustrated, Neutral, Satisfied).",
    )
    summary: str = Field(
        ...,
        description="Concise one-line summary of the issue (max 150 characters).",
    )
    action_item: str = Field(
        ..., description="Recommended immediate next step for support staff."
    )


def validate_and_normalize(raw_data: dict) -> TicketExtraction:
    """Validates incoming dictionary against Pydantic schema with auto-normalization for casing."""
    try:
        # Attempt direct validation
        return TicketExtraction(**raw_data)
    except ValidationError as e:
        # Normalization fallback layer: Fix case-sensitivity issues before rejecting
        if "urgency" in raw_data and isinstance(raw_data["urgency"], str):
            raw_data["urgency"] = raw_data["urgency"].capitalize()
        if "category" in raw_data and isinstance(raw_data["category"], str):
            raw_data["category"] = raw_data["category"].title()

        # Re-attempt validation after casing normalization
        try:
            return TicketExtraction(**raw_data)
        except ValidationError as e2:
            # Re-raise the *new* error if normalization fails to fix the structural issue
            raise e2 from e