import streamlit as st
from datetime import datetime

st.set_page_config(layout="wide")

# ---------------- SESSION STATE ----------------
if "show_create_page" not in st.session_state:
    st.session_state.show_create_page = False
if "edit_index" not in st.session_state:
    st.session_state.edit_index = None
if "dropdown_open" not in st.session_state:
    st.session_state.dropdown_open = None
if "fmtypes" not in st.session_state:
    st.session_state.fmtypes = [
        {"FMTypeID": "FMT001", "FMType_Name": "Accommodation", "FMType_Status": "Active", "icon": "🏠", "color": "#ff4d4f"},
        {"FMTypeID": "FMT002", "FMType_Name": "Insurance", "FMType_Status": "Active", "icon": "🛡️", "color": "#36a3f7"},
        {"FMTypeID": "FMT003", "FMType_Name": "Health Services", "FMType_Status": "Active", "icon": "🏥", "color": "#4caf50"},
        {"FMTypeID": "FMT004", "FMType_Name": "Transport", "FMType_Status": "Inactive", "icon": "🚌", "color": "#ff9800"},
    ]

# ---------------- CSS ----------------
st.markdown("""
<style>
.card {
    border-radius: 15px;
    padding: 20px;
    color: white;
    font-weight: 600;
    height: 150px;
    cursor: pointer;
    transition: 0.3s;
    margin-bottom: 20px;
    position: relative;
}
.card:hover { transform: scale(1.03); }
.card-icon { font-size: 30px; }

.menu-btn {
    background: transparent;
    border: none;
    font-size: 25px;
    font-weight: bold;
    cursor: pointer;
    color: white;
}

.dropdown-box {
    background: white;
    color: black;
    border-radius: 8px;
    padding: 8px 5px;
    position: absolute;
    right: 10px;
    top: 50px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.3);
    z-index: 999;
}
.dropdown-btn {
    width: 100%;
    text-align: left;
    padding: 6px;
    border: none;
    background: transparent;
    cursor: pointer;
}
.dropdown-btn:hover {
    background: #f0f0f0;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
col1, col2 = st.columns([0.8, 0.2])
with col1:
    st.title("📋 Facility Type Master")
with col2:
    if st.button("➕ Create New"):
        st.session_state.show_create_page = True
        st.session_state.edit_index = None

# ---------------- FUNCTION TO RENDER CARD ----------------
def render_card(idx, item):
    fm_name = item.get("FMType_Name", "Unknown")
    fm_icon = item.get("icon", "📌")
    fm_id = item.get("FMTypeID", "N/A")
    fm_color = item.get("color", "#8884d8")

    # Card background
    card = st.container()
    with card:
        st.markdown(
            f"""
            <div class='card' style='background:{fm_color}; position:relative;'>
                <div class='card-icon'>{fm_icon}</div>
                <div style='font-size:18px;'>{fm_name}</div>
                <div style='font-size:12px; opacity:0.9;'>ID: {fm_id}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Place 3-dots button using columns
        c1, c2, c3 = st.columns([0.65, 0.2, 0.15])
        with c3:
            if st.button("⋮", key=f"menu_{idx}"):
                st.session_state.dropdown_open = idx if st.session_state.dropdown_open != idx else None

        # Dropdown inside same card
        if st.session_state.dropdown_open == idx:
            st.markdown(
                """
                <div class='dropdown-box'>
                    <p style='margin:0;'>Options:</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if st.button("✏ Edit", key=f"edit_{idx}"):
                st.session_state.edit_index = idx
                st.session_state.show_create_page = True
                st.session_state.dropdown_open = None

            if st.button("🗑 Delete", key=f"delete_{idx}"):
                st.session_state.fmtypes.pop(idx)
                st.success("Deleted Successfully!")
                st.session_state.dropdown_open = None
                st.experimental_rerun()



# ---------------- DISPLAY CARDS ----------------
st.subheader("📦 Facility Types")
cards_per_row = 4
rows = [st.columns(cards_per_row) for _ in range((len(st.session_state.fmtypes) + cards_per_row - 1) // cards_per_row)]

for idx, item in enumerate(st.session_state.fmtypes):
    row = rows[idx // cards_per_row]
    col = row[idx % cards_per_row]
    with col:
        render_card(idx, item)

st.markdown("---")

# ---------------- CREATE / EDIT PAGE ----------------
if st.session_state.show_create_page:
    tab_create, tab_saved = st.tabs(["➕ Create Facility Type", "📑 Saved Facilities"])
    
    with tab_create:
        st.markdown("### ➕ Create / Edit Facility Type")

        if st.session_state.edit_index is not None:
            facility = st.session_state.fmtypes[st.session_state.edit_index]
            FMTypeID_default = facility.get("FMTypeID", "")
            FMType_Name_default = facility.get("FMType_Name", "")
            FMType_Status_default = facility.get("FMType_Status", "Active")
            FMType_Color_default = facility.get("color", "#8884d8")
            Icon_default = facility.get("icon", "📌")
        else:
            FMTypeID_default = ""
            FMType_Name_default = ""
            FMType_Status_default = "Active"
            FMType_Color_default = "#8884d8"
            Icon_default = "📌"

        FMTypeID = st.text_input("FMTypeID (Char 20)", value=FMTypeID_default)
        FMType_Name = st.text_input("FMType_Name (Char 50)", value=FMType_Name_default)
        FMType_Status = st.selectbox("FMType_Status", ["Active", "Inactive"], 
                                     index=0 if FMType_Status_default == "Active" else 1)
        FMType_Color = st.color_picker("Pick Card Color", value=FMType_Color_default)

        icon_options = ["🏠","🏥","🛡️","🚌","🍽️","💧","⚡","📌","📦","📝"]
        chosen_icon = st.selectbox("Choose Icon", icon_options, index=icon_options.index(Icon_default))

        colA, colB = st.columns([1,1])
        with colA:
            if st.button("💾 Save"):
                if FMTypeID and FMType_Name:
                    if st.session_state.edit_index is not None:
                        facility = st.session_state.fmtypes[st.session_state.edit_index]
                        facility.update({
                            "FMTypeID": FMTypeID,
                            "FMType_Name": FMType_Name,
                            "FMType_Status": FMType_Status,
                            "color": FMType_Color,
                            "icon": chosen_icon
                        })
                        st.success("Facility Updated Successfully!")
                        st.session_state.edit_index = None
                    else:
                        st.session_state.fmtypes.append({
                            "FMTypeID": FMTypeID,
                            "FMType_Name": FMType_Name,
                            "FMType_Status": FMType_Status,
                            "FMType_CreatedBy": "User01",
                            "FMType_CreatedDT": datetime.now().strftime("%Y-%m-%d %H:%M"),
                            "color": FMType_Color,
                            "icon": chosen_icon
                        })
                        st.success("Facility Added Successfully!")
                else:
                    st.warning("Please fill all required fields")

        with colB:
            if st.button("🔙 Back"):
                st.session_state.show_create_page = False
                st.session_state.edit_index = None

    with tab_saved:
        st.markdown("### 📑 Saved Facility Types")
        if st.session_state.fmtypes:
            st.table(st.session_state.fmtypes)
        else:
            st.info("No facilities saved yet.")
