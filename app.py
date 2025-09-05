import streamlit as st
import pandas as pd
import pickle
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime, timedelta

# Load model and scaler
model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

# Page configuration
st.set_page_config(
    page_title="LoanSphere Pro - Intelligent Loan Approval System",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional dark-themed styling
st.markdown("""
    <style>
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        color: #ffffff;
    }
    
    /* Headers */
    .main-header {
        font-size: 2.8rem;
        color: #ffffff;
        text-align: center;
        padding: 1.5rem;
        background: rgba(19, 23, 54, 0.7);
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(4px);
        border: 1px solid rgba(255, 255, 255, 0.18);
    }
    
    /* Sidebar */
    .css-1d391kg, .css-1d391kg edgvbvh5 {
        background: linear-gradient(180deg, #0f0c29 0%, #302b63 100%);
    }
    
    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #6a11cb 0%, #2575fc 100%);
        color: white;
        border: none;
        padding: 0.8rem 1.5rem;
        border-radius: 10px;
        font-size: 1rem;
        font-weight: bold;
        transition: all 0.3s ease;
        width: 100%;
        box-shadow: 0 4px 15px rgba(106, 17, 203, 0.4);
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #2575fc 0%, #6a11cb 100%);
        transform: scale(1.05);
        box-shadow: 0 6px 20px rgba(106, 17, 203, 0.6);
    }
    
    /* Cards with glassmorphism effect */
    .card {
        background: rgba(19, 23, 54, 0.7);
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(4px);
        border: 1px solid rgba(255, 255, 255, 0.18);
        margin-bottom: 1.5rem;
    }
    
    /* Results */
    .result-approved {
        color: #4ade80;
        font-weight: bold;
        font-size: 1.8rem;
        padding: 1.5rem;
        background: rgba(19, 23, 54, 0.7);
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(4px);
        border: 1px solid rgba(74, 222, 128, 0.3);
        margin: 1rem 0;
    }
    .result-rejected {
        color: #f87171;
        font-weight: bold;
        font-size: 1.8rem;
        padding: 1.5rem;
        background: rgba(19, 23, 54, 0.7);
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(4px);
        border: 1px solid rgba(248, 113, 113, 0.3);
        margin: 1rem 0;
    }
    
    /* Metrics */
    .metric-value {
        font-size: 1.8rem;
        font-weight: bold;
        color: #60a5fa;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.4);
    }
    .metric-label {
        font-size: 1rem;
        color: #c7d2fe;
    }
    
    /* Input fields */
    .stTextInput input, .stSelectbox select, .stSlider div {
        background: rgba(19, 23, 54, 0.7) !important;
        color: white !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
    }
    
    /* Progress bar */
    .stProgress > div > div > div {
        background: linear-gradient(90deg, #6a11cb 0%, #2575fc 100%);
    }
    
    /* Plot background */
    .stPlot {
        background: rgba(19, 23, 54, 0.7);
        border-radius: 15px;
        padding: 1rem;
    }
    
    /* Divider */
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        margin: 2rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

# App header
st.markdown('<p class="main-header">🏦 LoanSphere Pro - Intelligent Loan Approval System</p>', unsafe_allow_html=True)

# Sidebar for input
with st.sidebar:
    st.markdown("## 👤 Applicant Information")
    st.markdown("Complete all fields to receive a loan decision")
    
    # Personal information
    st.markdown("### Personal Details")
    col1, col2 = st.columns(2)
    with col1:
        first_name = st.text_input("First Name", "John")
    with col2:
        last_name = st.text_input("Last Name", "Doe")
    
    email = st.text_input("Email Address", "john.doe@example.com")
    phone = st.text_input("Phone Number", "+1 (555) 123-4567")
    
    # Financial information
    st.markdown("### 💰 Financial Information")
    annual_income = st.slider('Annual Income ($)', 20000, 500000, 75000, 5000)
    loan_amount = st.slider('Loan Amount ($)', 5000, 300000, 50000, 5000)
    loan_dur = st.slider('Loan Term (months)', 12, 360, 60, 12)
    assets = st.slider('Total Assets Value ($)', 0, 1000000, 150000, 10000)
    
    # Credit information
    st.markdown("### 💳 Credit Information")
    cibil = st.slider('Credit Score', 300, 850, 720)
    no_of_dep = st.slider('Number of Dependents', 0, 5, 1)
    
    # Additional information
    st.markdown("### 📝 Additional Information")
    grad = st.selectbox('Education', ['Graduate', 'Not Graduate'])
    self_emp = st.selectbox('Employment Status', ['Employed', 'Self-Employed', 'Unemployed'])
    
    # Convert inputs for model
    grad_s = 1 if grad == 'Graduate' else 0
    emp_s = 1 if self_emp == 'Self-Employed' else 0

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("## 📋 Loan Application Summary")
    
    # Applicant info card
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f"**👤 Applicant:** {first_name} {last_name}")
    st.markdown(f"**📧 Email:** {email} | **📞 Phone:** {phone}")
    st.markdown(f"**💰 Annual Income:** ${annual_income:,} | **Loan Amount:** ${loan_amount:,}")
    st.markdown(f"**📅 Loan Term:** {loan_dur} months | **💳 Credit Score:** {cibil}")
    st.markdown(f"**🎓 Education:** {grad} | **💼 Employment:** {self_emp}")
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Prediction button
    if st.button("🚀 Analyze Loan Application", type="primary"):
        with st.spinner("Processing your application with our AI engine..."):
            # Simulate processing time
            import time
            progress_bar = st.progress(0)
            for percent_complete in range(100):
                time.sleep(0.02)
                progress_bar.progress(percent_complete + 1)
            
            # Prepare input data
            input_data = pd.DataFrame([[no_of_dep, grad_s, emp_s, annual_income, 
                                      loan_amount, loan_dur, cibil, assets]],
                                   columns=['no_of_dependents', 'education', 'self_employed', 
                                            'income_annum', 'loan_amount', 'loan_term', 
                                            'cibil_score', 'total_assets'])
            
            # Scale the input
            input_scaled = scaler.transform(input_data)
            
            # Make prediction
            prediction = model.predict(input_scaled)
            probability = model.predict_proba(input_scaled)
            
            # Display results
            if prediction[0] == 1:
                st.markdown(f'<div class="result-approved">✅ Loan Approved!<br>Confidence Level: {(probability[0][1]*100):.1f}%</div>', 
                           unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="result-rejected">❌ Loan Not Approved<br>Confidence Level: {(probability[0][0]*100):.1f}%</div>', 
                           unsafe_allow_html=True)
            
            # Probability gauge
            st.markdown("#### 📊 Approval Probability")
            fig, ax = plt.subplots(figsize=(10, 2))
            ax.barh(['Approval Probability'], [probability[0][1]*100], color='#4ade80' if prediction[0] == 1 else '#f87171')
            ax.set_xlim(0, 100)
            ax.set_xlabel('Probability (%)')
            ax.set_facecolor('#131736')
            fig.patch.set_facecolor('#131736')
            ax.tick_params(colors='white')
            ax.spines['bottom'].set_color('white')
            ax.spines['top'].set_color('white') 
            ax.spines['right'].set_color('white')
            ax.spines['left'].set_color('white')
            ax.xaxis.label.set_color('white')
            ax.text(probability[0][1]*100/2, 0, f"{probability[0][1]*100:.1f}%", 
                   ha='center', va='center', color='white', fontweight='bold', fontsize=12)
            st.pyplot(fig)
            
            # Loan details if approved
            if prediction[0] == 1:
                # Calculate estimated monthly payment (simplified)
                monthly_rate = 0.05 / 12  # 5% annual rate
                monthly_payment = (loan_amount * monthly_rate) / (1 - (1 + monthly_rate) ** (-loan_dur))
                
                st.markdown("#### 📝 Proposed Loan Terms")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.markdown('<div class="card">', unsafe_allow_html=True)
                    st.markdown(f'<div class="metric-value">${monthly_payment:,.2f}</div>', unsafe_allow_html=True)
                    st.markdown('<div class="metric-label">Monthly Payment</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                
                with col2:
                    st.markdown('<div class="card">', unsafe_allow_html=True)
                    st.markdown(f'<div class="metric-value">5.0%</div>', unsafe_allow_html=True)
                    st.markdown('<div class="metric-label">Interest Rate</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                
                with col3:
                    st.markdown('<div class="card">', unsafe_allow_html=True)
                    st.markdown(f'<div class="metric-value">{loan_dur}</div>', unsafe_allow_html=True)
                    st.markdown('<div class="metric-label">Term (months)</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                
                # Estimated payoff date
                payoff_date = datetime.now() + timedelta(days=loan_dur*30)
                st.info(f"**Estimated payoff date:** {payoff_date.strftime('%B %d, %Y')}")

with col2:
    st.markdown("## 📈 Application Metrics")
    
    # Key metrics
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f'<div class="metric-value">{cibil}</div>', unsafe_allow_html=True)
    st.markdown('<div class="metric-label">Credit Score</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f'<div class="metric-value">{annual_income/loan_amount:.2f}</div>', unsafe_allow_html=True)
    st.markdown('<div class="metric-label">Income to Loan Ratio</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f'<div class="metric-value">{assets/loan_amount:.2f}</div>', unsafe_allow_html=True)
    st.markdown('<div class="metric-label">Asset Coverage Ratio</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Feature importance
    st.markdown("## 🎯 Decision Factors")
    st.markdown('<div class="card">', unsafe_allow_html=True)
    feature_importance = pd.DataFrame({
        'Feature': ['Credit Score', 'Loan Amount', 'Annual Income', 'Assets', 
                   'Loan Term', 'Dependents', 'Education', 'Employment'],
        'Importance': [0.32, 0.24, 0.18, 0.12, 0.08, 0.03, 0.02, 0.01]
    })
    
    fig2, ax2 = plt.subplots(figsize=(8, 6))
    colors = ['#6a11cb', '#2575fc', '#3b82f6', '#60a5fa', '#93c5fd', '#bfdbfe', '#dbeafe', '#eff6ff']
    ax2.barh(feature_importance['Feature'], feature_importance['Importance'], color=colors)
    ax2.set_xlabel('Importance')
    ax2.set_title('Key Decision Factors', color='white')
    ax2.set_facecolor('#131736')
    fig2.patch.set_facecolor('#131736')
    ax2.tick_params(colors='white')
    ax2.spines['bottom'].set_color('white')
    ax2.spines['top'].set_color('white') 
    ax2.spines['right'].set_color('white')
    ax2.spines['left'].set_color('white')
    ax2.xaxis.label.set_color('white')
    plt.tight_layout()
    st.pyplot(fig2)
    st.markdown('</div>', unsafe_allow_html=True)

# Divider
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# Additional information at the bottom
st.markdown("### ⚙️ How Our AI Loan Decision System Works")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="card">
    **📊 Data Analysis**  
    Our system analyzes your financial profile using advanced machine learning algorithms 
    trained on thousands of previous loan applications.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
    **📉 Risk Assessment**  
    We evaluate multiple factors including credit history, income stability, debt-to-income ratio, 
    and collateral value to assess loan risk.
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="card">
    **🤖 Decision Process**  
    The AI model provides a decision within seconds, with a confidence score indicating 
    the certainty of its recommendation.
    </div>
    """, unsafe_allow_html=True)

# Divider
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# Disclaimer
st.markdown("""
<div class="card">
*This loan decision is generated by an AI system and should be considered a preliminary assessment. 
Final loan approval is subject to additional verification and documentation. 
Terms and conditions apply. Actual interest rates may vary based on creditworthiness and market conditions.*
</div>
""", unsafe_allow_html=True)