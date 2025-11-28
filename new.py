import streamlit as st
from datetime import datetime

st.set_page_config(layout="wide")

# ---------------- SESSION STATE ----------------
if "show_create_page" not in st.session_state:
    st.session_state.show_create_page = False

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
    padding: 22px;
    color: white;
    font-weight: 600;
    height: 150px;
    cursor: pointer;
    transition: 0.3s;
}
.card:hover { transform: scale(1.03); }
.card-icon { font-size: 35px; margin-bottom: 10px; }
.form-box {
    background: #ffffff;
    padding: 20px;
    width: 400px;
    border-radius: 12px;
    border: 1px solid #ddd;
    margin-bottom: 20px;
}
.create-btn > button {
    background-color: #dc3545 !important;
    color: white !important;
    padding: 10px 20px !important;
    font-size: 16px !important;
    border-radius: 8px !important;
    font-weight: bold !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
col1, col2 = st.columns([0.8, 0.2])
with col1:
    st.title("📋 Facility Type Master")
with col2:
    st.markdown("<div class='create-btn'>", unsafe_allow_html=True)
    if st.button("➕ Create New"):
        st.session_state.show_create_page = True
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- DISPLAY CARDS ----------------
st.subheader("📦 Facility Types")
cols = st.columns(4)
for idx, item in enumerate(st.session_state.fmtypes):
    with cols[idx % 4]:
        st.markdown(
            f"""
            <div class="card" style="background:{item['color']}">
                <div class="card-icon">{item['icon']}</div>
                <div style="font-size:18px;">{item['FMType_Name']}</div>
                <div style="font-size:12px; opacity:0.9;">ID: {item['FMTypeID']}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown("---")

# ---------------- CREATE NEW PAGE ----------------
if st.session_state.show_create_page:
    
    # Three tabs inside Create New
    tab_create, tab_actions, tab_saved = st.tabs([
        "➕ Create Facility Type", "⚙️ Actions", "📑 Saved Facilities"
    ])

    # ---------------- TAB 1: CREATE ----------------
    with tab_create:
        st.markdown("### ➕ Create New Facility Type")
        st.markdown('<div class="form-box">', unsafe_allow_html=True)

        FMTypeID = st.text_input("FMTypeID (Char 20)", key="create_id")
        FMType_Name = st.text_input("FMType_Name (Char 50)", key="create_name")
        FMType_Status = st.selectbox("FMType_Status", ["Active", "Inactive"], key="create_status")

        colA, colB = st.columns([1,1])
        with colA:
            save_clicked = st.button("💾 Save", key="create_save")
        with colB:
            back_clicked = st.button("🔙 Back", key="create_back")

        if save_clicked:
            if FMTypeID and FMType_Name:
                st.session_state.fmtypes.append({
                    "FMTypeID": FMTypeID,
                    "FMType_Name": FMType_Name,
                    "FMType_Status": FMType_Status,
                    "FMType_CreatedBy": "User01",
                    "FMType_CreatedDT": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "icon": "📌",
                    "color": "#8884d8"
                })
                st.success("Facility Type Added Successfully!")
            else:
                st.warning("Please fill all required fields")

        if back_clicked:
            st.session_state.show_create_page = False

        st.markdown("</div>", unsafe_allow_html=True)

    # ---------------- TAB 2: ACTIONS ----------------
    with tab_actions:
        st.markdown("### ⚙️ Edit / Delete Facility Type")
        if st.session_state.fmtypes:
            all_ids = [f"{item['FMTypeID']} - {item['FMType_Name']}" for item in st.session_state.fmtypes]
            selected = st.selectbox("Select Facility Type", all_ids, key="actions_select")

            index = all_ids.index(selected)
            selected_item = st.session_state.fmtypes[index]

            st.text_input("FMTypeID", selected_item["FMTypeID"], disabled=True, key="act_id")
            updated_name = st.text_input("FMType_Name", selected_item["FMType_Name"], key="act_name")
            updated_status = st.selectbox(
                "FMType_Status",
                ["Active", "Inactive"],
                index=0 if selected_item["FMType_Status"]=="Active" else 1,
                key="act_status"
            )

            colX, colY = st.columns(2)
            with colX:
                if st.button("✏️ Update", key="btn_update"):
                    selected_item["FMType_Name"] = updated_name
                    selected_item["FMType_Status"] = updated_status
                    st.success("Updated Successfully!")
            with colY:
                if st.button("🗑 Delete", key="btn_delete"):
                    st.session_state.fmtypes.pop(index)
                    st.success("Deleted Successfully!")
                    st.rerun()
        else:
            st.info("No facilities available to edit or delete.")

    # ---------------- TAB 3: SAVED ----------------
    with tab_saved:
        st.markdown("### 📑 Saved Facility Types")
        if st.session_state.fmtypes:
            st.table(st.session_state.fmtypes)
        else:
            st.info("No facilities saved yet.")
