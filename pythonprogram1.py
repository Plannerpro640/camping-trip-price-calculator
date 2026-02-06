import streamlit as st


st.set_page_config(page_title="Trip Planner Pro", page_icon="🚌")
st.title("🚌 Organization Trip Calculator")
st.write("Plan your trip logistics and costs with ease.")
st.markdown("---")


st.header("Step 1: Trip Details")

col1, col2 = st.columns(2)

with col1:
    kids = st.number_input("How many kids?", min_value=1, value=150)
    kid_price = st.number_input("Child Admission ($)", value=10.00)
    lunch_cost = st.number_input("Lunch per person ($)", value=5.00)

with col2:
    
    ratio = st.slider("Adult to Kid Ratio (1 adult per X kids)", 1, 15, 6)
    adult_price = st.number_input("Adult Admission ($)", value=12.00)
    bus_cost = st.number_input("Cost per Bus ($)", value=700.00)


st.subheader("Optional Settings")
use_fund = st.checkbox("Subtract a pre-set fund (e.g., $2500) from total cost?")
fund_amount = 0.0
if use_fund:
    fund_amount = st.number_input("Fund Amount ($)", value=2500.0)


total_adults = (kids // ratio) + (1 if kids % ratio > 0 else 0)


total_people = kids + total_adults
num_buses = (total_people // 55) + (1 if total_people % 55 > 0 else 0)


total_admission = (kids * kid_price) + (total_adults * adult_price)
total_lunch = total_people * lunch_cost
total_transport = num_buses * bus_cost

grand_total = total_admission + total_lunch + total_transport
final_cost = grand_total - fund_amount
cost_per_kid = final_cost / kids


st.markdown("---")
st.header("Step 2: Results")

st.info(f"You will need **{total_adults} adults** and **{num_buses} buses** for this trip.")

c1, c2, c3 = st.columns(3)
c1.metric("Total Cost", f"${grand_total:,.2f}")
c2.metric("Fund Applied", f"-${fund_amount:,.2f}")
c3.metric("Final Cost per Kid", f"${cost_per_kid:,.2f}")