import streamlit as st
import pandas as pd
import plotly.express as px

# Title
st.title("🔐 Security & Governance Scanner Dashboard")

# Sidebar filters
st.sidebar.header("Filters")
selected_role = st.sidebar.selectbox("Select Role", ["Admin", "Analyst", "Viewer", "Custom"])
show_unused = st.sidebar.checkbox("Show Unused Access", value=True)
show_sensitive = st.sidebar.checkbox("Show Sensitive Data Risks", value=True)

# Sample Data
user_role_df = pd.DataFrame({
    "User": ["Alice", "Bob", "Charlie", "David"],
    "Role": ["Admin", "Analyst", "Viewer", "Admin"],
    "Privileges": [5, 3, 1, 5]
})

masking_policy_df = pd.DataFrame({
    "Table": ["Customer", "Transactions", "Employees"],
    "Masking Policy": ["Yes", "No", "No"],
    "Row-Level Security": ["Yes", "No", "Yes"]
})

sensitive_data_df = pd.DataFrame({
    "Table": ["Customer", "Transactions", "Employees"],
    "Contains Sensitive Data": ["Yes", "Yes", "No"],
    "Compliance Risk": ["High", "Medium", "Low"]
})

# Heatmap for Role-to-User Privileges
st.subheader("🔍 Role-to-User Privilege Heatmap")
heatmap_data = user_role_df.pivot_table(index="User", columns="Role", values="Privileges", fill_value=0)
fig = px.imshow(heatmap_data, text_auto=True, color_continuous_scale="Reds")
st.plotly_chart(fig)

# Overly Permissive Roles
st.subheader("⚠️ Overly Permissive Roles")
high_priv_roles = user_role_df[user_role_df["Privileges"] > 4]
st.dataframe(high_priv_roles)

# Missing Masking Policies
st.subheader("🚫 Missing Masking Policies or Row-Level Security")
missing_policies = masking_policy_df[(masking_policy_df["Masking Policy"] == "No") | (masking_policy_df["Row-Level Security"] == "No")]
st.dataframe(missing_policies)

# Sensitive Data Risks
if show_sensitive:
    st.subheader("🔒 Sensitive Data & Compliance Risks")
    st.dataframe(sensitive_data_df[sensitive_data_df["Contains Sensitive Data"] == "Yes"])

# Footer
st.markdown("---")
st.markdown("© 2025 Security & Governance Scanner | Built with Streamlit")
