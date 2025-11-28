import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io
from datetime import date, timedelta
import random
import string

# ---------------------------
# Helper functions
# ---------------------------
def init_state():
    if "user" not in st.session_state:
        st.session_state.user = None

    if "plans" not in st.session_state:
        st.session_state.plans = [
            {"name": "Red", "code": "red", "price": 5000, "insurance_limit": 50000,
             "facilities": ["Insurance", "Hotel Discount"], "color": "#FF4C4C"},
            {"name": "Blue", "code": "blue", "price": 10000, "insurance_limit": 100000,
             "facilities": ["Insurance", "Hotel Discount", "AC Service"], "color": "#4C6EFF"},
            {"name": "Gold", "code": "gold", "price": 20000, "insurance_limit": 200000,
             "facilities": ["Insurance", "Hotel Discount", "AC Service", "Priority Support"], "color": "#FFD700"},
        ]

    if "memberships" not in st.session_state:
        st.session_state.memberships = []

    # Auto refresh dropdown list
    st.session_state.membership_plan_options = [p["name"] for p in st.session_state.plans]

    if "show_add_plan_form" not in st.session_state:
        st.session_state.show_add_plan_form = False

    if "edit_plan_index" not in st.session_state:
        st.session_state.edit_plan_index = None


def format_currency(value):
    return f"₹{int(value):,}"


def generate_code(plan_code, username):
    suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))
    return f"{plan_code.upper()}-{username[:3].upper()}-{suffix}"


# ---------------------------
# Card Generation
# ---------------------------
def generate_card_image(name, plan_name, code, validity_days=365):
    width, height = 350, 200
    img = Image.new("RGB", (width, height), color="#1E1E1E")
    draw = ImageDraw.Draw(img)

    try:
        title_font = ImageFont.truetype("arial.ttf", 20)
        text_font = ImageFont.truetype("arial.ttf", 14)
        small_font = ImageFont.truetype("arial.ttf", 12)
    except:
        title_font = text_font = small_font = ImageFont.load_default()

    # Border
    border_color = "#FFD700"
    for i in range(2):
        draw.rounded_rectangle([5+i, 5+i, width-5-i, height-5-i], radius=15, outline=border_color)

    # Header
    draw.rectangle([0, 0, width, 40], fill="#FFD700")
    draw.text((15, 5), "Membership Card", fill="black", font=title_font)

    # Colors for badge
    default_colors = {"Red": "#FF4C4C", "Blue": "#4C6EFF", "Gold": "#FFD700"}
    badge_color = default_colors.get(plan_name, "#AAAAAA")

    draw.rectangle([width-100, 50, width-20, 80], fill=badge_color)
    draw.text((width-90, 55), plan_name, fill="white", font=text_font)

    draw.text((15, 55), f"Name: {name}", fill="white", font=text_font)
    draw.text((15, 85), f"Code: {code}", fill="white", font=text_font)
    draw.text((15, 115), f"Valid: {validity_days} days", fill="white", font=text_font)
    draw.text((10, height-25), "Powered by HelloChinni", fill="#CCCCCC", font=small_font)

    img_bytes = io.BytesIO()
    img.save(img_bytes, format="PNG")
    img_bytes.seek(0)
    return img_bytes


# ---------------------------
# Streamlit Setup
# ---------------------------
st.set_page_config(page_title="HelloChinni Membership", layout="wide")
init_state()

# ---------------------------
# Login Page
# ---------------------------
if st.session_state.user is None:
    st.title("HelloChinni — Membership Portal")
    st.subheader("Login")
    
    with st.form("login_form"):
        username = st.text_input("Enter username")
        submit = st.form_submit_button("Login")
    
    if submit:
        if username.strip() == "":
            st.error("Please enter username.")
        else:
            st.session_state.user = username.strip()
            st.success("Logged in successfully!")
            st.stop()


# ---------------------------
# Main UI
# ---------------------------
else:
    st.sidebar.write(f"Signed in as *{st.session_state.user}*")
    if st.sidebar.button("Logout"):
        st.session_state.user = None
        st.rerun()

    tabs = st.tabs(["Membership Overview", "Create Membership", "Generated Cards"])

    # ---------------- TAB 1 ----------------
    with tabs[0]:
        col_header, col_add = st.columns([4, 1])
        
        with col_header:
            st.header("Available Membership Plans")

        with col_add:
            if st.button("➕ Add Plan"):
                st.session_state.show_add_plan_form = True

        plans = st.session_state.plans
        cols_per_row = 3

        for i in range(0, len(plans), cols_per_row):
            row = st.columns(cols_per_row)

            for j, plan in enumerate(plans[i:i+cols_per_row]):
                plan_index = i + j
                bg_color = plan.get("color", "#AAAAAA")
                
                with row[j]:
                    st.markdown(
                        f"""
                        <div style="
                            background:{bg_color};
                            color:white;
                            border-radius:15px;
                            padding:20px;
                            margin-bottom:10px;
                            box-shadow:3px 3px 8px rgba(0,0,0,0.3);
                        ">
                            <h3>{plan['name']}</h3>
                            <p><b>Price:</b> {format_currency(plan['price'])}</p>
                            <p><b>Insurance:</b> {format_currency(plan['insurance_limit'])}</p>
                            <p><b>Facilities:</b> {", ".join(plan['facilities'])}</p>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    c1, c2 = st.columns([1, 1])
                    with c1:
                        if st.button("✏ Edit", key=f"edit_{plan_index}"):
                            st.session_state.edit_plan_index = plan_index
                            st.rerun()

                    with c2:
                        if st.button("🗑 Delete", key=f"delete_{plan_index}"):
                            st.session_state.plans.pop(plan_index)
                            st.success("Plan deleted!")
                            st.rerun()

        # -------- Add / Edit Plan Form --------
        if st.session_state.show_add_plan_form or st.session_state.edit_plan_index is not None:
            st.markdown("---")

            # ---- Edit ----
            if st.session_state.edit_plan_index is not None:
                st.subheader("Edit Plan")
                idx = st.session_state.edit_plan_index
                ep = st.session_state.plans[idx]

                name = st.text_input("Plan Name", ep["name"])
                price = st.number_input("Price (₹)", min_value=0, value=int(ep["price"]))
                insurance = st.number_input("Insurance Limit (₹)", min_value=0, value=int(ep["insurance_limit"]))
                facilities = st.text_area("Facilities (comma separated)", ", ".join(ep["facilities"]))
                color = st.color_picker("Plan Color", ep.get("color", "#AAAAAA"))

                c1, c2 = st.columns(2)
                with c1:
                    if st.button("💾 Save"):
                        st.session_state.plans[idx] = {
                            "name": name,
                            "code": ep["code"],
                            "price": price,
                            "insurance_limit": insurance,
                            "facilities": [x.strip() for x in facilities.split(",") if x.strip()],
                            "color": color
                        }
                        st.session_state.edit_plan_index = None
                        st.success("Plan updated!")
                        st.rerun()

                with c2:
                    if st.button("Cancel"):
                        st.session_state.edit_plan_index = None
                        st.rerun()

            # ---- Add New ----
            else:
                st.subheader("Create New Plan")

                name = st.text_input("Plan Name")
                price = st.number_input("Price (₹)", min_value=0)
                insurance = st.number_input("Insurance Limit (₹)", min_value=0)
                facilities = st.text_area("Facilities (comma separated)")
                color = st.color_picker("Plan Color", "#FF0000")

                c1, c2 = st.columns(2)
                with c1:
                    if st.button("💾 Save Plan"):
                        if name.strip() == "":
                            st.error("Plan name cannot be empty!")
                        else:
                            st.session_state.plans.append({
                                "name": name,
                                "code": name.lower(),
                                "price": price,
                                "insurance_limit": insurance,
                                "facilities": [x.strip() for x in facilities.split(",") if x.strip()],
                                "color": color
                            })
                            st.session_state.show_add_plan_form = False
                            st.success("Plan added!")
                            st.rerun()

                with c2:
                    if st.button("Cancel"):
                        st.session_state.show_add_plan_form = False
                        st.rerun()

    # ---------------- TAB 2 ----------------
    with tabs[1]:
        st.header("Create Membership")

        member_name = st.text_input("Member full name", st.session_state.user)

        selected_plan = st.selectbox("Select Plan", st.session_state.membership_plan_options)

        plan_obj = next((p for p in st.session_state.plans if p["name"] == selected_plan), None)

        code_generated = generate_code(plan_obj["code"], st.session_state.user)

        st.write("Price:", format_currency(plan_obj["price"]))
        st.write("Insurance limit:", format_currency(plan_obj["insurance_limit"]))
        st.write("Facilities:", ", ".join(plan_obj["facilities"]))

        validity_days = st.number_input("Validity Days", min_value=30, max_value=3650, value=365)

        if st.button("Save Membership & Generate Card"):
            card_bytes = generate_card_image(member_name, plan_obj["name"], code_generated, validity_days)
            membership = {
                "user": st.session_state.user,
                "member_name": member_name,
                "plan": plan_obj["name"],
                "code": code_generated,
                "valid_from": date.today().isoformat(),
                "valid_to": (date.today() + timedelta(days=validity_days)).isoformat(),
                "card_bytes": card_bytes,
            }
            st.session_state.memberships.append(membership)
            st.success("Membership Created Successfully!")

    # ---------------- TAB 3 ----------------
    with tabs[2]:
        st.header("Generated Membership Cards")

        if st.session_state.memberships:
            for m in st.session_state.memberships:
                st.subheader(f"{m['member_name']} — {m['plan']}")
                st.image(m["card_bytes"])
                st.download_button(
                    label="Download Card",
                    data=m["card_bytes"].getvalue(),
                    file_name=f"{m['code']}.png",
                    mime="image/png"
                )

                if st.button(f"Delete {m['code']}"):
                    st.session_state.memberships.remove(m)
                    st.rerun()

        else:
            st.info("No cards generated yet.")