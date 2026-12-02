
from itertools import combinations

from logic.coupon_rules import COUPONS
from logic.discount_calculator import (
    calculate_coupon_discount,
    validate_combination
)


# Exhaustive Search Algorithm

def run_exhaustive_search(cart, demo_mode=False):

    cart_total = sum(item["price"] for item in cart)

    coupon_ids = list(COUPONS.keys())

    best_combination = []
    best_discount = 0
    best_final_price = cart_total

    valid_count = 0
    invalid_count = 0

    # Check all possible coupon combinations
    for r in range(len(coupon_ids) + 1):

        for combination in combinations(coupon_ids, r):

            selected_coupons = list(combination)

            if validate_combination(
                selected_coupons,
                cart,
                demo_mode
            ):

                valid_count += 1

                total_discount = sum(
                    calculate_coupon_discount(coupon_id, cart)
                    for coupon_id in selected_coupons
                )

                total_discount = min(total_discount, cart_total)

                final_price = cart_total - total_discount

                if final_price < best_final_price:

                    best_combination = selected_coupons
                    best_discount = total_discount
                    best_final_price = final_price

            else:
                invalid_count += 1

    return {
        "best_combination": best_combination,
        "best_discount": best_discount,
        "best_final_price": best_final_price,
        "valid_count": valid_count,
        "invalid_count": invalid_count,
        "total_combinations": 2 ** len(coupon_ids)
    }


# Greedy Algorithm

def run_greedy(cart, demo_mode=False):

    cart_total = sum(item["price"] for item in cart)

    coupon_ids = list(COUPONS.keys())

    # Arrange coupons from highest to lowest discount
    coupon_priority = sorted(
        coupon_ids,
        key=lambda coupon_id: calculate_coupon_discount(coupon_id, cart),
        reverse=True
    )

    selected_coupons = []

    # Select coupons one by one
    for coupon_id in coupon_priority:

        trial_combination = selected_coupons + [coupon_id]

        if validate_combination(
            trial_combination,
            cart,
            demo_mode
        ):

            selected_coupons.append(coupon_id)

    total_discount = sum(
        calculate_coupon_discount(coupon_id, cart)
        for coupon_id in selected_coupons
    )

    total_discount = min(total_discount, cart_total)

    final_price = cart_total - total_discount

    return {
        "priority_order": coupon_priority,
        "selected_coupons": selected_coupons,
        "total_discount": total_discount,
        "final_price": final_price
    }
