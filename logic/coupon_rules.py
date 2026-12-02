
# Fixed Coupon Rules

COUPONS = {
    "C1": {
        "type": "percentage",
        "discount": 10,
        "category": "all"
    },

    "C2": {
        "type": "flat",
        "discount": 500,
        "category": "all"
    },

    "C3": {
        "type": "minimum_purchase",
        "discount": 700,
        "minimum_purchase": 5000
    },

    "C4": {
        "type": "percentage",
        "discount": 15,
        "category": "Electronics"
    },

    "C5": {
        "type": "percentage",
        "discount": 20,
        "category": "Clothing"
    },

    "C6": {
        "type": "percentage",
        "discount": 25,
        "category": "Footwear"
    }
}


# Original Non-combinable Coupon Pairs

INCOMPATIBLE_PAIRS = [
    ("C1", "C2"),
    ("C4", "C5")
]


# Additional Restrictions for Demonstration Mode

DEMO_INCOMPATIBLE_PAIRS = INCOMPATIBLE_PAIRS + [
    ("C1", "C4"),
    ("C1", "C6")
]


# Available Product Categories

CATEGORIES = [
    "Electronics",
    "Clothing",
    "Footwear"
]
