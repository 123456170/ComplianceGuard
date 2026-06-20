import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="ComplianceGuard", page_icon="🛡️", layout="wide")
st.title("🛡️ ComplianceGuard")
st.subheader("Enterprise IT Compliance & GRC Automation Agent")

st.sidebar.header("Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Gap Assessment", "Evidence Tracker", "Remediation Roadmap", "Report Generator"])

if page == "Dashboard":
    st.header("Compliance Dashboard")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Overall Compliance", "68%", "↑12%")
    with col2:
        st.metric("Critical Gaps", "7", "↓2")
    with col3:
        st.metric("Frameworks in Scope", "4")
    
    st.subheader("Compliance Heat Map")
    frameworks = ["ISO 27001", "SOC 2", "GDPR", "HIPAA"]
    scores = [72, 65, 81, 58]
    df = pd.DataFrame({"Framework": frameworks, "Compliance %": scores})
    st.bar_chart(df.set_index("Framework"))

elif page == "Gap Assessment":
    st.header("Compliance Gap Assessment")
    framework = st.selectbox("Select Framework", ["ISO/IEC 27001:2022", "SOC 2 Type II", "GDPR", "HIPAA", "PCI-DSS v4.0"])
    
    st.subheader("Control Assessment")
    control = st.text_input("Control ID (e.g., A.5.1)", "A.5.1")
    status = st.selectbox("Implementation Status", ["Implemented", "Partial", "Not Implemented", "N/A"])
    evidence = st.text_area("Evidence / Artifacts")
    
    if st.button("Assess & Save"):
        st.success(f"Control {control} assessed as {status} for {framework}")

elif page == "Evidence Tracker":
    st.header("Evidence Collection Checklist")
    data = {
        "Control ID": ["A.8.1", "CC6.1", "Article 32"],
        "Description": ["Asset Management", "Logical Access", "Security of Processing"],
        "Status": ["Collected", "Pending", "In Progress"],
        "Artifact": ["inventory.xlsx", "", "access_logs.pdf"]
    }
    df = pd.DataFrame(data)
    st.dataframe(df, use_container_width=True)
    
    uploaded_file = st.file_uploader("Upload Evidence Artifact", type=["pdf", "xlsx", "docx", "png"])
    if uploaded_file:
        st.success("Evidence uploaded successfully!")

elif page == "Remediation Roadmap":
    st.header("90-Day Remediation Roadmap")
    roadmap = pd.DataFrame({
        "Priority": ["Critical", "High", "Medium"],
        "Control": ["A.12.4", "CC7.2", "A.9.2"],
        "Gap": ["Logging incomplete", "Monitoring gaps", "Access reviews"],
        "Owner": ["IT Security", "Compliance Team", "HR"],
        "Due Date": ["2026-07-15", "2026-08-01", "2026-08-20"],
        "Status": ["In Progress", "Not Started", "Planned"]
    })
    st.dataframe(roadmap, use_container_width=True)

elif page == "Report Generator":
    st.header("Generate Compliance Report")
    if st.button("Generate Full Assessment Report"):
        st.markdown("### Compliance Assessment Report")
        st.write(f"**Framework:** ISO 27001")
        st.write(f"**Assessment Date:** {datetime.now().strftime('%Y-%m-%d')}")
        st.write("**Overall Compliance Score:** 68%")
        st.write("**Critical Gaps:** 7 | High: 12 | Medium: 18")
        st.success("Report generated! (In production, download as PDF/Word)")

st.sidebar.info("ComplianceGuard v1.0 - Local Edition\nNo API keys required. Built for enterprise GRC.")