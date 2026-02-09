import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import os
from dotenv import load_dotenv
import io
import requests
import json
import time

# --- CONFIGURATION and AUTHENTICATION ---
load_dotenv()
VISION_ENDPOINT = os.getenv("AZURE_FOUNDRY_ENDPOINT")
VISION_KEY = os.getenv("AZURE_FOUNDRY_KEY")

if not VISION_ENDPOINT or not VISION_KEY:
    st.error("🚨 Azure credentials not found! Please create a .env file with AZURE_FOUNDRY_ENDPOINT and AZURE_FOUNDRY_KEY.")
    st.stop()

# --- HELPER FUNCTIONS ---

def draw_bounding_boxes(image_data, objects):
    """Draws bounding boxes for detected objects on the image."""
    image = Image.open(io.BytesIO(image_data)).convert("RGB")
    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype("arial.ttf", 15)
    except IOError:
        font = ImageFont.load_default()

    for obj in objects:
        rect = obj["rectangle"]
        left = rect["x"]
        top = rect["y"]
        right = rect["x"] + rect["w"]
        bottom = rect["y"] + rect["h"]

        draw.rectangle([left, top, right, bottom], outline="lime", width=3)

        text = f"{obj['object']} ({obj['confidence']:.2f})"
        text_size = font.getbbox(text)
        text_width = text_size[2] - text_size[0]
        text_height = text_size[3] - text_size[1]

        draw.rectangle(
            [left, top, left + text_width + 4, top + text_height + 4],
            fill="lime",
        )
        draw.text((left + 2, top + 2), text, fill="black", font=font)

    return image


def generate_html_tag(tag, confidence):
    """Generates a styled HTML badge for a tag."""
    if confidence > 0.9:
        color = "#28a745"  # Green
    elif confidence > 0.7:
        color = "#fd7e14"  # Orange
    else:
        color = "#6c757d"  # Gray

    html = f"""
    <span style="background-color: {color}; color: white; padding: 5px 10px;
    margin: 2px; border-radius: 15px; display: inline-block;">
        {tag} ({confidence:.2f})
    </span>
    """
    return html


# --- STREAMLIT UI ---
st.set_page_config(page_title="Image Analyzer (REST API)", layout="wide")
st.title("🖼️ Image Analyzer (REST API)")
st.markdown("An image analyzer using direct REST API calls to Azure Vision.")

# --- SIDEBAR ---
st.sidebar.header("Upload Image")
uploaded_file = st.sidebar.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

st.sidebar.header("⚙️ Settings")
confidence_threshold = st.sidebar.slider(
    "Confidence Threshold for Tags", 0.0, 1.0, 0.5, 0.05
)

if uploaded_file is not None:
    image_data = uploaded_file.getvalue()
    st.sidebar.image(image_data, caption="Uploaded Image", width='stretch')

    if st.sidebar.button("Analyze Image"):
        with st.spinner("Analyzing... This may take a moment."):

            # --- ANALYZE API ---
            analyze_url = f"{VISION_ENDPOINT.rstrip('/')}/vision/v3.2/analyze"
            headers = {
                "Ocp-Apim-Subscription-Key": VISION_KEY,
                "Content-Type": "application/octet-stream",
            }
            params = {"visualFeatures": "Objects,Tags,Description"}

            try:
                analyze_response = requests.post(
                    analyze_url, headers=headers, params=params, data=image_data
                )
                analyze_response.raise_for_status()
                analysis = analyze_response.json()
            except requests.exceptions.RequestException as e:
                st.error(f"Error calling Vision Analyze API: {e}")
                st.error(f"Full URL used: {analyze_url}")
                st.stop()

            # --- OBJECT DETECTION ---
            st.subheader("📦 Object Detection")
            if not analysis.get("objects"):
                st.write("No objects detected.")
            else:
                image_with_boxes = draw_bounding_boxes(image_data, analysis["objects"])
                st.image(image_with_boxes, caption="Detected Objects", width='stretch')

            tab1, tab2, tab3 = st.tabs(
                ["🏷️ Tags & Description", "📄 Text in Image (OCR)", "⚙️ Raw Data"]
            )

            # --- TAB 1: TAGS & DESCRIPTION ---
            with tab1:
                st.subheader("Description")
                if analysis.get("description", {}).get("captions"):
                    desc = analysis["description"]["captions"][0]
                    st.success(
                        f"**Description:** {desc['text']} (Confidence: {desc['confidence']:.2f})"
                    )
                else:
                    st.write("No description generated.")

                st.subheader(f"Tags (Confidence > {confidence_threshold:.2f})")
                if not analysis.get("tags"):
                    st.write("No tags found.")
                else:
                    filtered_tags = [
                        tag
                        for tag in analysis["tags"]
                        if tag["confidence"] >= confidence_threshold
                    ]

                    if not filtered_tags:
                        st.warning("No tags meet the selected confidence threshold.")
                    else:
                        tag_html = "".join(
                            [
                                generate_html_tag(tag["name"], tag["confidence"])
                                for tag in filtered_tags
                            ]
                        )
                        st.markdown(tag_html, unsafe_allow_html=True)

            # --- TAB 2: OCR ---
            with tab2:
                st.subheader("Text in Image (OCR)")
                read_url = f"{VISION_ENDPOINT.rstrip('/')}/vision/v3.2/read/analyze"

                try:
                    read_response = requests.post(read_url, headers=headers, data=image_data)
                    read_response.raise_for_status()
                except requests.exceptions.RequestException as e:
                    st.error(f"Error calling Vision Read API: {e}")
                    st.stop()

                operation_location = read_response.headers["Operation-Location"]

                ocr_analysis = {}
                st.write("Extracting text...")
                poll_attempts = 0
                max_poll_attempts = 10

                while poll_attempts < max_poll_attempts:
                    try:
                        result_response = requests.get(operation_location, headers=headers)
                        result_response.raise_for_status()
                        ocr_analysis = result_response.json()

                        if ocr_analysis["status"] in ["succeeded", "failed"]:
                            break

                        time.sleep(1)
                        poll_attempts += 1
                    except requests.exceptions.RequestException as e:
                        st.error(f"Error polling OCR results: {e}")
                        break

                if poll_attempts >= max_poll_attempts:
                    st.warning("Max polling attempts reached. OCR results might not be ready yet.")

                if ocr_analysis.get("status") == "succeeded":
                    read_results = ocr_analysis.get("analyzeResult", {}).get("readResults", [])
                    if not read_results:
                        st.write("No text found in the image.")
                    else:
                        for page in read_results:
                            for line in page["lines"]:
                                st.text(line["text"])
                elif ocr_analysis.get("status") == "failed":
                    st.error("OCR analysis failed.")

            # --- TAB 3: RAW DATA ---
            with tab3:
                st.subheader("Raw JSON Responses")
                st.write("Analyze API Response:")
                st.json(analysis)
                st.write("Read API Response:")
                st.json(ocr_analysis)

else:
    st.info("Upload an image and click 'Analyze Image' to see the results.")
