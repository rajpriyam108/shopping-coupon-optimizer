
import streamlit as st
import pandas as pd

from data.products import PRODUCTS, DEFAULT_CART
from logic.coupon_rules import COUPONS, CATEGORIES
from logic.algorithms import run_exhaustive_search, run_greedy


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Shopping Coupon Optimizer",
    page_icon="🛒",
    layout="wide"
)


# --------------------------------------------------
# SESSION STATE INITIALIZATION
# --------------------------------------------------

if "cart" not in st.session_state:
    st.session_state.cart = [item.copy() for item in DEFAULT_CART]

if "results" not in st.session_state:
    st.session_state.results = None


# --------------------------------------------------
# PAGE HEADING
# --------------------------------------------------

st.title("🛒 Multi-Category Shopping Coupon Optimizer")

st.write(
    "Explore products, build your shopping cart, "
    "and find the best valid coupon combination."
)

st.divider()


# --------------------------------------------------
# PRODUCT CATALOGUE
# --------------------------------------------------

st.header("📦 Product Catalogue")

with st.expander("View Available Products", expanded=True):

    catalogue_df = pd.DataFrame(PRODUCTS)

    for category in CATEGORIES:

        st.subheader(category)

        category_products = catalogue_df[
            catalogue_df["category"] == category
        ]

        st.dataframe(
            category_products[["name", "price"]],
            hide_index=True,
            use_container_width=True
        )


# --------------------------------------------------
# ADD PRODUCT TO CART
# --------------------------------------------------

st.header("🛍️ Shopping Cart")

product_names = [product["name"] for product in PRODUCTS]

col1, col2 = st.columns([3, 1])

with col1:

    selected_product = st.selectbox(
        "Select a product to add",
        product_names
    )

with col2:

    st.write("")
    st.write("")

    if st.button("➕ Add to Cart", use_container_width=True):

        product = next(
            item for item in PRODUCTS
            if item["name"] == selected_product
        )

        st.session_state.cart.append(product.copy())

        st.session_state.results = None

        if "cart_editor" in st.session_state:
            del st.session_state["cart_editor"]

        st.rerun()


# --------------------------------------------------
# EDITABLE SHOPPING CART
# --------------------------------------------------

st.subheader("Edit Your Shopping Cart")

cart_df = pd.DataFrame(st.session_state.cart)

edited_cart = st.data_editor(
    cart_df,
    num_rows="dynamic",
    use_container_width=True,
    hide_index=True,
    key="cart_editor",
    column_config={

        "name": st.column_config.TextColumn(
            "Product Name",
            required=True
        ),

        "category": st.column_config.SelectboxColumn(
            "Category",
            options=CATEGORIES,
            required=True
        ),

        "price": st.column_config.NumberColumn(
            "Price (₹)",
            min_value=0,
            step=100,
            required=True
        )
    }
)

cart_items = edited_cart.to_dict("records")


# Update cart when edited

if cart_items != st.session_state.cart:

    st.session_state.cart = cart_items

    st.session_state.results = None


# --------------------------------------------------
# CART TOTAL
# --------------------------------------------------

cart_total = sum(
    item["price"] for item in cart_items
)

st.metric(
    "Total Cart Value",
    f"₹{cart_total:,.2f}"
)


st.divider()


# --------------------------------------------------
# AVAILABLE COUPONS
# --------------------------------------------------

st.header("🎟️ Available Coupons")

coupon_descriptions = {
    "C1": "10% discount on entire cart",
    "C2": "₹500 flat discount",
    "C3": "₹700 off on minimum purchase of ₹5,000",
    "C4": "15% discount on Electronics",
    "C5": "20% discount on Clothing",
    "C6": "25% discount on Footwear"
}

coupon_data = []

for coupon_id, description in coupon_descriptions.items():

    coupon_data.append({
        "Coupon": coupon_id,
        "Offer": description
    })

st.dataframe(
    pd.DataFrame(coupon_data),
    hide_index=True,
    use_container_width=True
)


# --------------------------------------------------
# OPTIMIZATION MODE SELECTION
# --------------------------------------------------

st.divider()

st.header("⚙️ Run Coupon Optimization")

selected_mode = st.radio(
    "Select Optimization Mode",
    ["Normal Mode", "Demonstration Mode"],
    horizontal=True
)

demo_mode = selected_mode == "Demonstration Mode"


if selected_mode == "Normal Mode":

    st.info(
        "Normal Mode: Uses the original coupon compatibility rules."
    )

else:

    st.warning(
        "Demonstration Mode: Uses additional hypothetical "
        "coupon restrictions to demonstrate the difference "
        "between Exhaustive Search and Greedy Algorithm."
    )


# --------------------------------------------------
# RUN BOTH ALGORITHMS
# --------------------------------------------------

if st.button(
    "🚀 Run Both Algorithms",
    type="primary",
    use_container_width=True
):

    if not cart_items:

        st.warning("Please add at least one product to your cart.")

    else:

        exhaustive_result = run_exhaustive_search(
            cart_items,
            demo_mode=demo_mode
        )

        greedy_result = run_greedy(
            cart_items,
            demo_mode=demo_mode
        )

        st.session_state.results = {
            "exhaustive": exhaustive_result,
            "greedy": greedy_result,
            "mode": selected_mode
        }


# --------------------------------------------------
# DISPLAY OPTIMIZATION RESULTS
# --------------------------------------------------

if (
    st.session_state.results is not None
    and st.session_state.results["mode"] == selected_mode
):

    exhaustive = st.session_state.results["exhaustive"]

    greedy = st.session_state.results["greedy"]

    st.divider()

    st.header("📊 Optimization Results")

    st.caption(f"Results for: {selected_mode}")


    # ----------------------------------------------
    # EXHAUSTIVE SEARCH RESULTS
    # ----------------------------------------------

    st.subheader("1. Exhaustive Search")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Best Discount",
        f"₹{exhaustive['best_discount']:,.2f}"
    )

    col2.metric(
        "Final Price",
        f"₹{exhaustive['best_final_price']:,.2f}"
    )

    col3.metric(
        "Valid Combinations",
        exhaustive["valid_count"]
    )

    st.write(
        "**Best Coupon Combination:**",
        ", ".join(exhaustive["best_combination"])
        if exhaustive["best_combination"]
        else "No coupons selected"
    )

    st.write(
        f"Invalid Combinations: {exhaustive['invalid_count']}"
    )

    st.write(
        f"Total Combinations Checked: "
        f"{exhaustive['total_combinations']}"
    )


    st.divider()


    # ----------------------------------------------
    # GREEDY ALGORITHM RESULTS
    # ----------------------------------------------

    st.subheader("2. Greedy Algorithm")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Discount",
        f"₹{greedy['total_discount']:,.2f}"
    )

    col2.metric(
        "Final Price",
        f"₹{greedy['final_price']:,.2f}"
    )

    col3.metric(
        "Coupons Selected",
        len(greedy["selected_coupons"])
    )

    st.write(
        "**Coupon Priority Order:**",
        " → ".join(greedy["priority_order"])
    )

    st.write(
        "**Selected Coupons:**",
        ", ".join(greedy["selected_coupons"])
        if greedy["selected_coupons"]
        else "No coupons selected"
    )


    st.divider()


    # ----------------------------------------------
    # ALGORITHM COMPARISON
    # ----------------------------------------------

    st.subheader("3. Algorithm Comparison")

    comparison_df = pd.DataFrame({

        "Algorithm": [
            "Exhaustive Search",
            "Greedy Algorithm"
        ],

        "Discount (₹)": [
            exhaustive["best_discount"],
            greedy["total_discount"]
        ],

        "Final Price (₹)": [
            exhaustive["best_final_price"],
            greedy["final_price"]
        ]
    })

    st.dataframe(
        comparison_df,
        hide_index=True,
        use_container_width=True
    )


    # ----------------------------------------------
    # FINAL COMPARISON MESSAGE
    # ----------------------------------------------

    price_difference = (
        greedy["final_price"] -
        exhaustive["best_final_price"]
    )

    if price_difference == 0:

        st.success(
            "Both algorithms found the same final price!"
        )

    elif price_difference > 0:

        st.success(
            f"Exhaustive Search found a better solution! "
            f"It saves ₹{price_difference:,.2f} more "
            f"than Greedy Algorithm."
        )

    else:

        st.warning(
            "Unexpected result: Greedy found a lower final price."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Multi-Category Shopping Coupon Optimizer | "
    "Exhaustive Search vs Greedy Algorithm"
)
