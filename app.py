import streamlit as st
import re

from services.lookup_service import get_order
from services.complaint_service import classify_complaint
from services.ticket_service import create_ticket
from conversation.state_manager import initialize

initialize()

st.title("Food Delivery Complaint Assistant")

user_input = st.text_input(
    "Describe your complaint"
)

if user_input:

    match = re.search(
        r'FD\d+',
        user_input.upper()
    )

    if match:

        order_id = match.group()

        order = get_order(order_id)

        if order:

            st.session_state.order_id = order_id

            issue = classify_complaint(user_input)

            st.session_state.issue = issue

            st.success(
                f"Order Found: {order_id}"
            )

            st.json(order)

            if issue == "missing_item":
                resolution = "Refund Approved"

            elif issue == "wrong_item":
                resolution = "Replacement Approved"

            elif issue == "damaged_food":
                resolution = "50% Refund Approved"

            elif issue == "late_delivery":
                resolution = "100 Rs Coupon"

            else:
                resolution = "Support Review"

            st.write(
                f"Issue: {issue}"
            )

            st.write(
                f"Resolution: {resolution}"
            )

            if st.button(
                "Confirm Complaint"
            ):

                ticket = create_ticket(
                    order_id,
                    issue
                )

                st.success(
                    f"Ticket Generated: {ticket}"
                )

        else:

            st.error(
                "Order Not Found"
            )

    else:

        st.warning(
            "Please enter a valid Order ID."
        )