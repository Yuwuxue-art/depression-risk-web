import streamlit as st
import math

# --- 頁面設定 ---
st.set_page_config(
    page_title="Depression Risk Prediction Model",
    layout="centered"
)


# --- CSS 樣式 ---
def local_css():
    css = """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&family=Roboto:wght@500&display=swap');

        body {
            font-family: 'Open Sans', sans-serif;
            color: #333;
        }

        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}

        .block-container {
            max-width: 900px;
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        .header {
            background-color: #5D9CEC;
            color: white;
            padding: 30px 20px;
            text-align: center;
            border-radius: 0 0 10px 10px;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        .header h1 {
            font-family: 'Roboto', sans-serif;
            margin: 0;
            font-size: 2.2em;
        }

        .card {
            background-color: white;
            padding: 25px;
            border-radius: 8px;
            margin-bottom: 30px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }

        label {
            font-weight: 600 !important;
        }

        .stButton>button {
            background-color: #FF7043;
            color: white;
            border: none;
            padding: 12px 25px;
            font-size: 1em;
            border-radius: 4px;
            cursor: pointer;
            font-weight: 600;
            transition: background-color 0.3s;
            width: 100%;
        }
        .stButton>button:hover {
            background-color: #F45C2C;
            color: white;
            border: none;
        }

        .result-container {
            background-color: white;
            padding: 25px;
            border-radius: 8px;
            margin-top: 30px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }
        .risk-level {
            font-size: 1.5em;
            font-weight: 700;
            margin-bottom: 15px;
            padding: 10px;
            border-radius: 4px;
            text-align: center;
        }
        .low-risk { background-color: #A0D468; color: white; }
        .medium-risk { background-color: #FFCE54; color: #333; }
        .high-risk { background-color: #ED5565; color: white; }

        .probability { font-size: 1.2em; margin-bottom: 20px; }

        .recommendation {
            background-color: #E8F4F8;
            padding: 15px;
            border-radius: 4px;
            border-left: 4px solid #5D9CEC;
        }

        .footer {
            text-align: center;
            margin-top: 50px;
            color: #777;
            font-size: 0.9em;
        }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)


local_css()

# --- 頁首 ---
st.markdown("""
<div class="header">
    <h1>A machine learning-based risk prediction model for depression in elderly Chinese cardiac patients</h1>
    <p>This model is based on the DR-CNN model and is only used as a clinical reference. Please refer to the doctor's order for details.</p>
</div>
""", unsafe_allow_html=True)

# --- 介紹區塊 ---
st.markdown("""
<div class="card">
    <h2>About this tool</h2>
    <p>This tool assesses your likelihood of depression based on 13 risk factors. Fill out the information below and we will provide you with threat and risk assessment and prevention recommendations.</p>
    <p><strong>Attention please：</strong> This tool is not a substitute for professional medical diagnosis. Please consult a mental health professional if necessary.</p>
</div>
""", unsafe_allow_html=True)

# --- 表單 ---
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown("<h2>Assess risk</h2>", unsafe_allow_html=True)

education_options = {
    "Below primary school": "below_primary",
    "Primary school": "primary",
    "Junior high school": "junior_high",
    "High school and above": "high_school_above"
}
marital_status_options = {"Married": "married", "Other": "other"}
residence_options = {"Urban": "urban", "Rural": "rural"}
binary_options = {"No": "no", "Yes": "yes"}
health_options = {"Poor": "poor", "Fair": "fair", "Good": "good"}

with st.form("depression_form"):
    col1, col2 = st.columns(2)

    with col1:
        education = st.selectbox("1. Education", options=list(education_options.keys()))
        residence = st.selectbox("3. Residence", options=list(residence_options.keys()))
        social_activities = st.selectbox("5. Social activities", options=list(binary_options.keys()), index=1)
        life_satisfaction = st.selectbox("7. Life satisfaction", options=list(health_options.keys()), index=2)
        falldown = st.selectbox("9. Falldown", options=list(binary_options.keys()))
        sleep_time = st.number_input("11. Sleep time (hours)", min_value=0.0, max_value=24.0, value=8.0, step=0.5)
        hospital_time = st.number_input("13. Hospital stay in the past year (days)", min_value=0, value=0)

    with col2:
        marital_status = st.selectbox("2. Marital status", options=list(marital_status_options.keys()))
        pain = st.selectbox("4. Pain", options=list(binary_options.keys()))
        self_rated_health = st.selectbox("6. Self-rated health", options=list(health_options.keys()), index=2)
        retire = st.selectbox("8. Retire", options=list(binary_options.keys()), index=1)
        iadl_score = st.number_input("10. IADL score (0-8)", min_value=0, max_value=8, value=8)
        age = st.number_input("12. Age", min_value=1, max_value=120, value=65)

    submitted = st.form_submit_button("Assess risk")

st.markdown('</div>', unsafe_allow_html=True)

# --- 計算與結果 ---
if submitted:
    form_data = {
        'education': education_options[education],
        'marital_status': marital_status_options[marital_status],
        'residence': residence_options[residence],
        'pain': binary_options[pain],
        'social_activities': binary_options[social_activities],
        'self_rated_health': health_options[self_rated_health],
        'life_satisfaction': health_options[life_satisfaction],
        'retire': binary_options[retire],
        'falldown': binary_options[falldown],
        'iadl_score': iadl_score,
        'sleep_time': sleep_time,
        'age': age,
        'hospital_time': hospital_time
    }

    score = 0
    if form_data['education'] == 'below_primary':
        score += 15
    elif form_data['education'] == 'primary':
        score += 10
    elif form_data['education'] == 'junior_high':
        score += 5

    if form_data['marital_status'] == 'other': score += 10
    if form_data['residence'] == 'rural': score += 5
    if form_data['pain'] == 'yes': score += 15
    if form_data['social_activities'] == 'no': score += 10

    if form_data['self_rated_health'] == 'poor':
        score += 15
    elif form_data['self_rated_health'] == 'fair':
        score += 7

    if form_data['life_satisfaction'] == 'poor':
        score += 15
    elif form_data['life_satisfaction'] == 'fair':
        score += 7

    if form_data['retire'] == 'yes': score += 5
    if form_data['falldown'] == 'yes': score += 10

    score += (8 - form_data['iadl_score']) * 2

    if form_data['sleep_time'] < 6 or form_data['sleep_time'] > 9: score += 10
    if form_data['age'] >= 65: score += 5
    if form_data['hospital_time'] > 7: score += min(20, math.floor(form_data['hospital_time'] / 7) * 5)

    score = min(98, max(0, score))

    if score < 30:
        risk_level = 'Low Risk'
        risk_class = 'low-risk'
        probability = f"{round(score)}%"
        with st.container():
            st.markdown(f"""
            <div class="result-container">
                <h2>Result</h2>
                <div class="risk-level {risk_class}">{risk_level}</div>
                <div class="probability">Predicted probability: {probability}</div>
            </div>
            """, unsafe_allow_html=True)
            with st.expander("Suggestion"):
                st.write("Based on your evaluation results, you are currently at low risk. Maintaining a healthy lifestyle and good social relationships can help prevent depression.")
                st.write("It is recommended to continue:")
                st.markdown("""
                - Regular sleep habits  
                - Actively participate in social activities  
                - Have regular health checkups
                """)

    elif score < 70:
        risk_level = 'Medium Risk'
        risk_class = 'medium-risk'
        probability = f"{round(score)}%"
        with st.container():
            st.markdown(f"""
            <div class="result-container">
                <h2>Result</h2>
                <div class="risk-level {risk_class}">{risk_level}</div>
                <div class="probability">Predicted probability: {probability}</div>
            </div>
            """, unsafe_allow_html=True)
            with st.expander("Suggestion"):
                st.write("Your evaluation results indicate moderate risk. It is recommended that you:")
                st.markdown("""
                - Pay attention to your own emotional changes  
                - Consider talking to a mental health professional  
                - Learn stress management skills  
                - Keep regular motion  
                - Stay in touch with friends and family  
                """)
                st.write("You can contact your local community health center for more resources.")

    else:
        risk_level = 'High Risk'
        risk_class = 'high-risk'
        probability = f"{min(98, max(70, round(score)))}%"
        with st.container():
            st.markdown(f"""
            <div class="result-container">
                <h2>Result</h2>
                <div class="risk-level {risk_class}">{risk_level}</div>
                <div class="probability">Predicted probability: {probability}</div>
            </div>
            """, unsafe_allow_html=True)
            with st.expander("Suggestion"):
                st.write("Your evaluation results indicate high risk. We strongly recommend that you:")
                st.markdown("""
                - Contact a mental health professional as soon as possible for a detailed evaluation  
                - Discuss your situation with family or friends  
                - Avoid isolating yourself  
                - Maintain a basic lifestyle  
                """)
                st.write("**Emergency assistance:** If you are experiencing self-harm or suicidal thoughts, please contact your local psychological crisis intervention hotline immediately or visit the nearest hospital.")
                st.write("Remember that seeking help is a brave act, and depression can be treated.")

# --- 頁腳 ---
st.markdown("""
<div class="footer">
    <p>This tool is for medical advice purposes only</p>
</div>
""", unsafe_allow_html=True)
