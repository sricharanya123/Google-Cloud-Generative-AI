# ===============================
# Civil Engineering Insight Studio
# app.py (google-genai version)
# ===============================

from dotenv import load_dotenv
import streamlit as st
import os
from PIL import Image
from google import genai
from google.genai import types

import sys
# --------------------------------
# Load environment variables
# --------------------------------
load_dotenv()
st.sidebar.text(f"Python: {sys.executable}")
st.sidebar.text(f"Path: {sys.path[:3]}")

# Initialize Gemini Client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# --------------------------------
# Streamlit Page Config
# --------------------------------
st.set_page_config(
    page_title="Civil Engineering Insight Studio",
    page_icon="🏗️",
    layout="wide"
)

# --------------------------------
# Sidebar UI
# --------------------------------
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3233/3233515.png", width=100)
    st.title("Settings")
    model_choice = st.selectbox("Select Model", ["gemini-flash-latest", "gemini-2.0-flash", "gemini-2.5-flash"], index=0)
    st.info("Upload an image of a structure or construction site for a professional analysis.")

# --------------------------------
# Main UI
# --------------------------------
st.title("🏗️ Civil Engineering Insight Studio")
st.markdown("""
Welcome to the **Civil Engineering Insight Studio**. This AI-powered tool provides professional structural analysis and engineering reports based on uploaded images.
""")

# --------------------------------
# User Inputs
# --------------------------------
uploaded_file = st.file_uploader(
    "📷 Upload structure image (JPG, JPEG, PNG)...",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    col1, col2 = st.columns([1, 1])
    with col1:
        image = Image.open(uploaded_file)
        st.image(image, use_container_width=True, caption="Uploaded Image")
    
    with col2:
        st.subheader("📌 Analysis Context")
        input_text = st.text_area("Additional context or specific focus (Optional):", 
                                 placeholder="e.g., focus on the column connections or the foundation stage.")
        
        # --------------------------------
        # Prompt for Model
        # --------------------------------
        input_prompt = """
You are a professional civil engineer and structural analyst.

Analyze the provided image carefully and generate a detailed civil engineering report.

Your analysis must include:

1. Structure Type:
   - Building, bridge, dam, road, foundation, etc.

2. Materials Identified:
   - Concrete, reinforced concrete, steel, bricks, asphalt, etc.
   - Estimate visible material usage

3. Construction Method:
   - Cast-in-place
   - Precast
   - Steel frame
   - RCC structure
   - Load-bearing

4. Structural Components:
   - Columns
   - Beams
   - Slabs
   - Trusses
   - Foundations
   - Retaining walls

5. Project Stage (if construction site):
   - Foundation stage
   - Framing stage
   - Finishing stage

6. Engineering Observations:
   - Structural stability indicators
   - Load distribution
   - Possible challenges
   - Safety concerns

7. Professional Summary:
   - Overall structural assessment
"""
        
        # --------------------------------
        # Button Action
        # --------------------------------
        if st.button("🚀 Generate Engineering Report", use_container_width=True):
            with st.spinner("🔄 Analyzing structure and generating report..."):
                try:
                    image_bytes = uploaded_file.getvalue()
                    mime_type = uploaded_file.type

                    # Build content list
                    content_parts = [
                        types.Part.from_bytes(
                            data=image_bytes,
                            mime_type=mime_type
                        ),
                        input_prompt
                    ]
                    
                    if input_text:
                        content_parts.insert(0, f"Additional Context: {input_text}")

                    response = client.models.generate_content(
                        model=model_choice,
                        contents=content_parts
                    )

                    st.success("✅ Analysis Complete!")
                    st.divider()
                    st.subheader("📄 Detailed Civil Engineering Report")
                    st.markdown(response.text)

                except Exception as e:
                    st.error(f"❌ Error during analysis: {e}")
else:
    st.info("👆 Please upload an image to start the analysis.")

# --------------------------------
# Footer
# --------------------------------
st.markdown("---")
st.caption("© 2026 Civil Engineering Insight Studio ")
