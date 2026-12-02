
from logic.coupon_rules import (
    COUPONS,
    INCOMPATIBLE_PAIRS,
    DEMO_INCOMPATIBLE_PAIRS
)


# Calculate Individual Coupon Discount

def calculate_coupon_discount(coupon_id, cart):

    coupon = COUPONS[coupon_id]

    cart_total = sum(item["price"] for item in cart)

    # Percentage Discount
    if coupon["type"] == "percentage":

        category = coupon["category"]

        if category == "all":
            eligible_amount = cart_total

        else:
            eligible_amount = sum(
                item["price"] for item in cart
                if item["category"] == category
            )

        discount = eligible_amount * coupon["discount"] / 100

    # Flat Discount
    elif coupon["type"] == "flat":

        discount = min(coupon["discount"], cart_total)

    # Minimum Purchase Discount
    elif coupon["type"] == "minimum_purchase":

        if cart_total >= coupon["minimum_purchase"]:
            discount = min(coupon["discount"], cart_total)
        else:
            discount = 0

    return discount


# Validate Coupon Combination

def validate_combination(selected_coupons, cart, demo_mode=False):

    cart_total = sum(item["price"] for item in cart)

    # Select rules according to the mode
    if demo_mode:
        incompatible_pairs = DEMO_INCOMPATIBLE_PAIRS
    else:
        incompatible_pairs = INCOMPATIBLE_PAIRS

    # Check individual coupon eligibility
    for coupon_id in selected_coupons:

        coupon = COUPONS[coupon_id]

        if coupon["type"] == "minimum_purchase":

            if cart_total < coupon["minimum_purchase"]:
                return False

        if coupon["type"] == "percentage":

            category = coupon["category"]

            if category != "all":

                category_exists = any(
                    item["category"] == category for item in cart
                )

                if not category_exists:
                    return False

    # Check incompatible coupon pairs
    for pair in incompatible_pairs:

        if pair[0] in selected_coupons and pair[1] in selected_coupons:
            return False

    return True
