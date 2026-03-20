import streamlit as st
import cli_tool
import time
import hashlib

st.set_page_config(page_title="Forensic Toolkit", layout="wide")

st.title("🔍 Portable Forensic Toolkit")
st.write("Simulated digital forensic investigation tool")

# -------------------------
# Device selectie
# -------------------------
device = st.selectbox(
    "Select device",
    ["USB Drive", "Hard Drive", "Mobile Device"]
)

# -------------------------
# Buttons in columns (mooier UI)
# -------------------------
col1, col2 = st.columns(2)

with col1:
    if st.button("Detect Device"):
        result = cli_tool.detect_device()
        st.success(f"{result} ({device})")

with col2:
    if st.button("Analyze Files"):
        files = cli_tool.analyze_files()
        st.write("📂 Found files:")
        st.write(files)

# -------------------------
# Create forensic image (met progress + bestand)
# -------------------------
if st.button("Create Forensic Image"):
    st.info(f"Imaging {device}...")

    progress = st.progress(0)
    for i in range(100):
        time.sleep(0.01)
        progress.progress(i + 1)

    # Fake evidence image maken
    with open("evidence.img", "w") as f:
        f.write("FAKE FORENSIC IMAGE DATA")

    st.success("✅ Image created: evidence.img")

# -------------------------
# File upload + hashing (REALISTISCH)
# -------------------------
st.subheader("📁 Evidence Upload & Analysis")

uploaded_file = st.file_uploader("Upload evidence file")

if uploaded_file is not None:
    content = uploaded_file.read()

    st.write("Filename:", uploaded_file.name)
    st.write("File size:", len(content), "bytes")

    # Hash genereren (forensisch belangrijk!)
    hash_value = hashlib.sha256(content).hexdigest()

    st.subheader("🔐 File Hash (SHA256)")
    st.code(hash_value)

# -------------------------
# Hash via CLI tool (extra knop)
# -------------------------
if st.button("Verify Integrity (SHA256)"):
    hash_value = cli_tool.generate_hash()
    st.code(hash_value)

# -------------------------
# Rapport genereren + downloaden
# -------------------------
st.subheader("📄 Generate Report")

if st.button("Generate Report"):
    report = "=== Forensic Report ===\n"
    report += f"Device: {device}\n"
    report += "Status: Completed\n"
    report += "Actions:\n"
    report += "- Device detected\n"
    report += "- Image created\n"
    report += "- Analysis performed\n"

    st.download_button(
        label="⬇️ Download Report",
        data=report,
        file_name="forensic_report.txt"
    )

# -------------------------
# Timeline (forensisch inzicht)
# -------------------------
st.subheader("📅 Activity Timeline")

timeline = [
    "12:01 - Device connected",
    "12:02 - Imaging started",
    "12:03 - Hash generated",
    "12:05 - Analysis complete"
]

for event in timeline:
    st.write(event)

# -------------------------
# Forensic log
# -------------------------
st.subheader("🔎 Forensic Log")

st.text("Step 1: Device detected")
st.text("Step 2: Imaging started")
st.text("Step 3: Hash verification complete")
st.text("Step 4: Analysis complete")