import streamlit as st
import numpy as np
from PIL import Image
from model_loader import load_tflite_model, predict_with_tflite
from illegal_dumping import *
from waste_info import waste_details
import streamlit.components.v1 as components
from sustainability import *
from rewards import *
from analytics import *
from recycling_centers import *
from report_generator import *

import plotly.express as px

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="EcoSort AI 2.0",
    page_icon="🌍",
    layout="wide"
)

# =====================================================
# LOAD MODEL
# =====================================================

interpreter = load_tflite_model()

# =====================================================
# SESSION STATE
# =====================================================

if "total_points" not in st.session_state:
    st.session_state.total_points = 0

if "items_scanned" not in st.session_state:
    st.session_state.items_scanned = 0

if "analytics_data" not in st.session_state:
    st.session_state.analytics_data = initialize_analytics()


# =====================================================
# CLASS LABELS
# =====================================================

class_names = [
    "Cardboard",
    "Glass",
    "Metal",
    "Paper",
    "Plastic",
    "Trash"
]

# =====================================================
# CUSTOM CSS
# =====================================================
st.markdown("""
<style>

/* Main App Background */

.stApp{
    background: linear-gradient(
    135deg,
    #C8E6C9,
    #A5D6A7,
    #81C784
    );
}

/* Hero Section */

.hero{
    background: rgba(255,255,255,0.25);

    backdrop-filter: blur(18px);

    border: 2px solid rgba(255,255,255,0.3);

    padding: 40px;

    border-radius: 30px;

    text-align:center;

    color:#1B5E20;

    box-shadow:
    0 8px 32px rgba(0,0,0,0.15);

    margin-bottom:20px;
}

/* Result Box */

.result-box{

    background: rgba(255,255,255,0.75);

    backdrop-filter: blur(15px);

    border-radius:25px;

    padding:25px;

    border-left:8px solid #2E7D32;

    box-shadow:
    0 8px 30px rgba(0,0,0,0.12);

    color:#1B5E20;
}

/* Metric Cards */

[data-testid="metric-container"]{

    background: rgba(255,255,255,0.85);

    backdrop-filter: blur(10px);

    border-radius:20px;

    padding:20px;

    box-shadow:
    0px 6px 20px rgba(0,0,0,0.10);

    border-top:5px solid #43A047;
}

/* Sidebar */

section[data-testid="stSidebar"]{

    background:
    linear-gradient(
    180deg,
    #1B5E20,
    #2E7D32,
    #388E3C
    );
}

/* Sidebar Text */

section[data-testid="stSidebar"] *{
    color:white;
}

/* Headers */

h1,h2,h3{
    color:#1B5E20 !important;
}

/* General Text */

p,div,label,span{
    color:#1B5E20;
}

/* Buttons */

.stButton>button{

    background:
    linear-gradient(
    135deg,
    #2E7D32,
    #66BB6A
    );

    color:white;

    border:none;

    border-radius:15px;

    font-weight:bold;

    padding:12px 25px;

    transition:0.3s;
}

.stButton>button:hover{

    transform:scale(1.05);

    box-shadow:
    0 0 20px #66BB6A;
}

/* Upload Box */

[data-testid="stFileUploader"]{

    background:
    rgba(255,255,255,0.7);

    border:3px dashed #2E7D32;

    border-radius:20px;

    padding:20px;
}

/* Progress Bar */

.stProgress > div > div > div > div{

    background:#2E7D32;
}

/* Footer */

.footer{

    background:
    rgba(255,255,255,0.25);

    backdrop-filter: blur(15px);

    border-radius:25px;

    padding:30px;

    text-align:center;

    color:#1B5E20;

    box-shadow:
    0 8px 25px rgba(0,0,0,0.15);
}

</style>
""", unsafe_allow_html=True)
# =====================================================
# IMAGE PREPROCESSING
# =====================================================

def preprocess_image(image):

    image = image.convert("RGB")

    image = image.resize((224,224))

    image = np.array(image)

    image = image.astype("float32") / 255.0

    image = np.expand_dims(
        image,
        axis=0
    )

    return image

# =====================================================
# PREDICTION FUNCTION
# =====================================================

def predict_waste(image):

    prediction = predict_with_tflite(interpreter, image)

    confidence = float(
        np.max(prediction)
    )

    predicted_class = class_names[
        np.argmax(prediction)
    ]

    return predicted_class, confidence

# =====================================================
# SIDEBAR
# =====================================================
with st.sidebar:

    st.markdown("""
    <div style="
        color:white;
        font-size:40px;
        font-weight:900;
        text-align:center;
        margin-bottom:20px;
    ">
    🌍 EcoSort AI
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "Navigation",
        [
            "♻️ Waste Classification",
            "🚨 Illegal Dumping Detection",
            "🏃 Eco Runner Game",
            "📊 Analytics Dashboard",
            "🏆 EcoPoints",
            "📄 Sustainability Report",
            "📚 Sustainability Encyclopedia"
        ]
    )
# =====================================================
# HERO SECTION
# =====================================================

st.markdown("""
<div class="hero">
<h1 style="
font-size:70px;
font-weight:900;
color:#1B5E20;
">
🌿 EcoSort AI
</h1>

<h3 style="
color:#2E7D32;
font-size:28px;
">
AI for a Sustainable Tomorrow
</h3>

<p style="
font-size:20px;
color:#33691E;
">
Transforming Waste Into Environmental Impact
</p>
            

<h3>
AI-Powered Sustainable Waste
Management Platform
</h3>

<p>
Smart Classification • Recycling Guidance
• Sustainability Analytics
</p>

<h2>
🏙️ SDG 11 |
♻️ SDG 12 |
🌎 SDG 13
</h2>

</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
background:linear-gradient(90deg,#43A047,#26A69A);
padding:15px;
border-radius:15px;
text-align:center;
color:black;
font-size:20px;
font-weight:bold;
margin-bottom:20px;
">
🌱 Every Correct Recycling Decision Helps Build a Sustainable Future 🌎
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
background:rgba(255,255,255,0.7);
backdrop-filter:blur(10px);
padding:20px;
border-radius:20px;
text-align:center;
font-size:22px;
font-weight:bold;
color:#1B5E20;
box-shadow:0px 0px 20px rgba(76,175,80,0.4);
margin-bottom:20px;
">
🌱 Every Item You Recycle Today Creates A Greener Tomorrow 🌎
</div>
""", unsafe_allow_html=True)



# =====================================================
# SDG CARDS
# =====================================================

s1,s2,s3 = st.columns(3)

with s1:

    st.success("""
### 🏙️ SDG 11

Sustainable Cities
and Communities
""")

with s2:

    st.warning("""
### ♻️ SDG 12

Responsible Consumption
and Production
""")

with s3:

    st.info("""
### 🌎 SDG 13

Climate Action
""")

st.markdown("---")

# =====================================================
# KPI DASHBOARD
# =====================================================

m1,m2,m3,m4 = st.columns(4)

with m1:
    st.metric(
        "Waste Categories",
        "6"
    )

with m2:
    st.metric(
        "AI Model",
        "MobileNetV2"
    )

with m3:
    st.metric(
        "SDGs Covered",
        "3"
    )

with m4:
    st.metric(
        "Technology",
        "AI + CV"
    )

st.markdown("---")

st.subheader("🎯 UN Sustainable Development Goals Impact")

sdg1,sdg2,sdg3 = st.columns(3)

with sdg1:
    st.progress(85)
    st.success("🏙️ SDG 11 Progress")

with sdg2:
    st.progress(90)
    st.success("♻️ SDG 12 Progress")

with sdg3:
    st.progress(88)
    st.success("🌍 SDG 13 Progress")
    
# =====================================================
# ILLEGAL DUMPING DETECTION PAGE
# =====================================================

if page == "🚨 Illegal Dumping Detection":

    st.markdown("""
    <div class="hero">
    <h1>🚨 Illegal Dumping Detection</h1>
    <h3>AI-Based Environmental Risk Assessment</h3>
    </div>
    """, unsafe_allow_html=True)

    dump_file = st.file_uploader(
        "Upload Area Image",
        type=["jpg","jpeg","png"],
        key="dump_detection"
    )

    if dump_file:

        image = Image.open(dump_file)

        st.image(
            image,
            use_container_width=True
        )

        waste_type, confidence, risk = detect_illegal_dumping(
            image
        )

        st.subheader("🔍 Inspection Result")

        c1,c2,c3 = st.columns(3)

        with c1:
            st.metric(
                "Detected Waste",
                waste_type
            )

        with c2:
            st.metric(
                "Confidence",
                f"{confidence*100:.2f}%"
            )

        with c3:
            st.metric(
                "Risk Level",
                risk
            )

        st.markdown("---")

        if risk == "High":

            st.error(
                "🚨 HIGH RISK ILLEGAL DUMPING DETECTED"
            )

        elif risk == "Medium":

            st.warning(
                "⚠️ MODERATE ENVIRONMENTAL RISK"
            )

        else:

            st.success(
                "✅ LOW ENVIRONMENTAL RISK"
            )

        st.markdown("---")

        st.subheader(
            "🌍 Environmental Impact Assessment"
        )

        if risk == "High":

            st.error("""
• Soil Contamination

• Water Pollution

• Methane Emissions

• Public Health Risk
""")

        elif risk == "Medium":

            st.warning("""
• Plastic Pollution

• Wildlife Harm

• Visual Pollution
""")

        else:

            st.success("""
Area appears environmentally safe.
""")

        st.markdown("---")

        st.subheader(
            "📍 Smart City Alert System"
        )

        if risk == "High":

            st.error(
                "Municipality Alert Generated"
            )

            st.info(
                "Priority Cleanup Required Within 24 Hours"
            )

        elif risk == "Medium":

            st.warning(
                "Area Added To Monitoring List"
            )

        else:

            st.success(
                "No Action Required"
            )

    st.stop()
#=====================
#Encylopedia
#=====================
if page == "📚 Sustainability Encyclopedia":

    st.subheader(
        "📚 Sustainability Encyclopedia"
    )

    with open(
        "sustainability_encyclopedia.html",
        "r",
        encoding="utf-8"
    ) as f:

        html_content = f.read()

    st.components.v1.html(
        html_content,
        height=5000,
        scrolling=True
    )

    st.stop()
# =====================================================
# ECO RUNNER GAME
# =====================================================
if page == "🏃 Eco Runner Game":

    with open("eco_runner.html","r") as f:
        game_html = f.read()

    components.html(
        game_html,
        height=700,
        scrolling=False
    )

    st.stop()
# =====================================================
# IMAGE UPLOAD
# =====================================================

left,right = st.columns([1,1])

with left:

    st.subheader(
        "📤 Upload Waste Image"
    )

    uploaded_file = st.file_uploader(
        "Choose an image",
        type=["jpg","jpeg","png"]
    )

    if uploaded_file:

        image = Image.open(
            uploaded_file
        )

        st.image(
            image,
            caption="Uploaded Image",
            use_container_width=True
        )
# =====================================================
# PREDICTION RESULTS
# =====================================================

if uploaded_file:

    waste_type, confidence = predict_waste(
        image
    )

    # =====================================================
    # SUSTAINABILITY CALCULATIONS
    # =====================================================

    carbon_saved = get_carbon_saved(
        waste_type
    )

    water_saved = get_water_saved(
        waste_type
    )

    energy_saved = get_energy_saved(
        waste_type
    )

    score, level = get_sustainability_score(
        confidence
    )

    points = calculate_points(
        waste_type
    )

    st.session_state.total_points += points

    st.session_state.items_scanned += 1

    badge = get_badge(
        st.session_state.total_points
    )

    st.session_state.analytics_data = update_analytics(
        st.session_state.analytics_data,
        waste_type
    )

    # =====================================================
    # AI ANALYSIS
    # =====================================================

    with right:

        st.subheader(
            "🔍 AI Analysis"
        )

        st.markdown(
            f"""
            <div class="result-box">

            <h2>Detected Waste Category</h2>

            <h1>{waste_type}</h1>

            <h3>
            Confidence:
            {confidence*100:.2f}%
            </h3>

            </div>
            """,
            unsafe_allow_html=True
        )

        st.success(
            f"♻️ Disposal Advice: "
            f"{waste_details[waste_type]['disposal']}"
        )

        st.info(
            f"🌍 Impact: "
            f"{waste_details[waste_type]['impact']}"
        )

    st.markdown("---")

    # =====================================================
    # SUSTAINABILITY SCORE
    # =====================================================

    st.subheader(
        "🌱 Sustainability Score"
    )

    st.progress(score)

    st.success(
        f"Score: {score}/100 | {level}"
    )

    st.markdown("---")

    # =====================================================
    # ENVIRONMENTAL IMPACT
    # =====================================================

    st.subheader(
        "📊 Environmental Impact Dashboard"
    )

    c1,c2,c3 = st.columns(3)

    with c1:

        st.metric(
            "CO₂ Saved",
            f"{carbon_saved} kg"
        )

    with c2:

        st.metric(
            "Water Saved",
            f"{water_saved} L"
        )

    with c3:

        st.metric(
            "Energy Saved",
            f"{energy_saved} kWh"
        )

    st.markdown("---")

    # =====================================================
    # ECO POINTS
    # =====================================================

    st.subheader(
        "🏆 EcoPoints Reward System"
    )

    r1,r2,r3 = st.columns(3)

    with r1:

        st.metric(
            "Points Earned",
            points
        )

    with r2:

        st.metric(
            "Total Points",
            st.session_state.total_points
        )

    with r3:

        st.metric(
            "Items Scanned",
            st.session_state.items_scanned
        )

    st.success(
        f"Current Badge: {badge}"
    )

    st.markdown("---")

    # =====================================================
    # SUSTAINABILITY FACTS
    # =====================================================

    facts = {

        "Plastic":
        "Only about 9% of plastic waste is recycled globally.",

        "Paper":
        "Recycling one ton of paper can save approximately 17 trees.",

        "Glass":
        "Glass can be recycled endlessly without quality loss.",

        "Metal":
        "Recycling aluminum saves up to 95% of manufacturing energy.",

        "Cardboard":
        "Cardboard is one of the most recyclable materials.",

        "Trash":
        "Landfills produce methane, a major greenhouse gas."
    }

    st.info(
        f"🌱 Sustainability Fact: "
        f"{facts[waste_type]}"
    )

    st.markdown("---")

    # =====================================================
    # AI SUSTAINABILITY ADVISOR
    # =====================================================

    advisor_messages = {

        "Plastic":
        "Reduce single-use plastics and choose reusable alternatives whenever possible.",

        "Paper":
        "Recycling paper conserves forests and reduces water consumption.",

        "Glass":
        "Glass is infinitely recyclable and should be separated properly.",

        "Metal":
        "Metal recycling saves significant energy compared to raw material extraction.",

        "Cardboard":
        "Flatten cardboard before recycling to improve transport efficiency.",

        "Trash":
        "Consider reducing consumption and reusing products before disposal."
    }

    st.markdown(
        f"""
        <div class="hero">

        <h2>
        🤖 AI Sustainability Advisor
        </h2>

        <p>
        {advisor_messages[waste_type]}
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    # =====================================================
    # RECYCLING CENTER FINDER
    # =====================================================

    st.subheader(
        "♻️ Recommended Recycling Centers"
    )

    centers = get_recycling_centers(
        waste_type
    )

    for center in centers:

        st.success(center)

    st.markdown("---")

        # =====================================================
    # ANALYTICS DASHBOARD
    # =====================================================

    st.subheader(
        "📈 Waste Analytics Dashboard"
    )

    analytics_data = st.session_state.analytics_data

    pie_fig = px.pie(
        names=list(analytics_data.keys()),
        values=list(analytics_data.values()),
        title="Waste Distribution"
    )

    st.plotly_chart(
        pie_fig,
        use_container_width=True
    )

    bar_fig = px.bar(
        x=list(analytics_data.keys()),
        y=list(analytics_data.values()),
        title="Waste Category Frequency"
    )

    st.plotly_chart(
        bar_fig,
        use_container_width=True
    )

    st.markdown("---")

    # =====================================================
    # SDG IMPACT DASHBOARD
    # =====================================================

    st.subheader(
        "🌍 SDG Impact Dashboard"
    )

    d1,d2,d3,d4 = st.columns(4)

    with d1:
        st.metric(
            "CO₂ Reduction",
            f"{carbon_saved} kg"
        )

    with d2:
        st.metric(
            "Water Conserved",
            f"{water_saved} L"
        )

    with d3:
        st.metric(
            "Energy Saved",
            f"{energy_saved} kWh"
        )

    with d4:
        st.metric(
            "EcoPoints",
            st.session_state.total_points
        )

    st.markdown("---")

    # =====================================================
    # PDF REPORT GENERATOR
    # =====================================================

    st.subheader(
        "📄 Sustainability Report"
    )

    if st.button(
        "Generate PDF Report"
    ):

        report_file = generate_report(
            waste_type,
            confidence,
            carbon_saved,
            water_saved,
            energy_saved
        )

        st.success(
            "Report Generated Successfully!"
        )

        with open(
            report_file,
            "rb"
        ) as pdf_file:

            st.download_button(
                label="⬇ Download PDF Report",
                data=pdf_file,
                file_name=f"{waste_type}_report.pdf",
                mime="application/pdf"
            )

    st.markdown("---")

    # =====================================================
    # PROJECT IMPACT SUMMARY
    # =====================================================

    st.subheader(
        "🌱 EcoSort AI Impact"
    )

    st.success(
        """
EcoSort AI helps citizens make environmentally responsible
waste disposal decisions.

Benefits:

✅ Improves Recycling Accuracy

✅ Reduces Landfill Waste

✅ Conserves Water Resources

✅ Saves Energy

✅ Supports Climate Action

✅ Promotes Sustainable Living

✅ Supports SDG 11, SDG 12 and SDG 13
"""
    )

else:

    st.info(
        "📸 Upload an image to start AI analysis."
    )



st.markdown("---")

st.subheader("🌎 Global Impact Tracker")

g1,g2,g3,g4 = st.columns(4)

with g1:
    st.metric("Trees Saved", "12,450")

with g2:
    st.metric("CO₂ Reduced", "85 Tons")

with g3:
    st.metric("Plastic Recycled", "32 Tons")

with g4:
    st.metric("Citizens Impacted", "5,200")
# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown(
"""
<div class="footer">

<h2>
🌍 Building a Sustainable Future with AI
</h2>

<p>
EcoSort AI 2.0
</p>

<p>
AI-Powered Sustainable Waste Management Platform
</p>

<p>
Powered by TensorFlow • Streamlit • Plotly
</p>

<p>
Supporting SDG 11 • SDG 12 • SDG 13
</p>

</div>
""",
unsafe_allow_html=True
)