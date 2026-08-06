import streamlit as st
import pandas as pd
import time

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="National Investor Literacy & Governance Trust",
    page_icon="🏛️",
    layout="wide"
)

# --- SESSION STATE INITIALIZATION ---
if "escrow" not in st.session_state:
    st.session_state.escrow = 400.00
if "points" not in st.session_state:
    st.session_state.points = 80
if "quiz_history" not in st.session_state:
    st.session_state.quiz_history = []
if "vote_history" not in st.session_state:
    st.session_state.vote_history = []

def get_tier(pts):
    if pts >= 150:
        return "Omega Steward"
    elif pts >= 100:
        return "Alpha Steward"
    elif pts >= 50:
        return "Beta Steward"
    return "Gamma Steward"

# --- HEADER SECTION ---
st.title("🏛️ The National Investor Literacy & Governance Trust")
st.caption("CSR-Funded (Section 135, Schedule VII) Shareholder Platform")

# User Profile Inputs
col_a, col_b, col_c = st.columns(3)
with col_a:
    st.text_input("Investor Name", value="Samarth Sharad Bhalerao")
with col_b:
    st.text_input("PAN Number", value="ABCPS1234F")
with col_c:
    st.text_input("UPI Escrow ID", value="samarth.bhalerao@upi")

# Live Stats Bar
st.markdown("---")
stat_1, stat_2, stat_3 = st.columns(3)
stat_1.metric("Escrow Balance", f"₹{st.session_state.escrow:.2f}")
stat_2.metric("Governance Score", f"{st.session_state.points} pts")
stat_3.metric("Current Status Tier", get_tier(st.session_state.points))
st.markdown("---")

# --- NAVIGATION TABS ---
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    " Daily Byte Quiz",
    " Active Governance Votes",
    " Tier Matrix",
    " Ledger",
    " Authenticity & Compliance",
    "🎭 How Voting Works"
])

# TAB 1: QUIZ
with tab1:
    st.subheader("Test your knowledge to earn Escrow rewards!")
    q1 = st.radio("1. What is the most effective corporate mechanism to reduce greenwashing risk?", [
        "A. Increasing marketing spend on sustainability campaigns",
        "B. Mandating third-party ESG audits & transparent reporting metrics",
        "C. Publishing annual pledges without verifiable targets",
        "D. Changing corporate branding to green colors"
    ])
    q2 = st.radio("2. Under Indian Companies Act, Section 135, what percentage of net profits must be spent on CSR?", ["A. 1%", "B. 2%", "C. 5%", "D. 10%"])
    q3 = st.radio("3. What constitutes a 'Related Party Transaction' requiring audit committee approval?", [
        "A. Transactions with external retail customers",
        "B. Business deals between a company and its directors/subsidiaries",
        "C. Open market stock purchases",
        "D. Regular employee salary payments"
    ])
    q4 = st.radio("4. Which Schedule outlines permitted CSR activities?", ["A. Schedule V", "B. Schedule VI", "C. Schedule VII", "D. Schedule XI"])
    q5 = st.radio("5. What is the primary purpose of a Whistleblower Policy?", [
        "A. To penalize low-performing employees",
        "B. To provide a secure channel for reporting illegal or unethical practices",
        "C. To manage public relations during a crisis",
        "D. To handle customer returns and refunds"
    ])
    q6 = st.radio("6. Independent directors serve a maximum of how many consecutive terms?", ["A. 1 term", "B. 2 terms", "C. 3 terms", "D. Unlimited terms"])

    if st.button("Submit Quiz & Claim Reward"):
        correct = [
            "B. Mandating third-party ESG audits & transparent reporting metrics",
            "B. 2%",
            "B. Business deals between a company and its directors/subsidiaries",
            "C. Schedule VII",
            "B. To provide a secure channel for reporting illegal or unethical practices",
            "B. 2 terms"
        ]
        user_ans = [q1, q2, q3, q4, q5, q6]
        score = sum(1 for u, c in zip(user_ans, correct) if u == c)
        reward = score * 25
        
        st.session_state.escrow += reward
        st.session_state.points += (score * 10)
        st.session_state.quiz_history.append({"Score": f"{score}/6", "Reward": f"₹{reward}"})
        
        st.success(f"🎉 CONGRATULATIONS! You scored {score}/6 and earned ₹{reward}.00 Credited to Escrow Payout Wallet!")
        st.rerun()

# TAB 2: VOTING
with tab2:
    st.subheader("Exercise voting rights on key corporate proposals (Earn ₹100 per vote)")
    mandates = [
        {"id": "MND-001", "company": "Zeta Tech Ltd", "proposal": "Approve 35% increase in executive remuneration package."},
        {"id": "MND-002", "company": "IndoCarbon Energy", "proposal": "Mandate independent third-party carbon audits for major projects."},
        {"id": "MND-003", "company": "Apex Healthcare Solutions", "proposal": "Appoint two additional independent directors."},
        {"id": "MND-004", "company": "Nexus Logistics Inc.", "proposal": "Reallocate 40% of CSR funds from local education programs to corporate technology incubators."}
    ]

    for m in mandates:
        with st.expander(f"🏢 {m['company']} (Ref: {m['id']})", expanded=True):
            st.write(f"**Proposal:** {m['proposal']}")
            v_col1, v_col2 = st.columns(2)
            with v_col1:
                vote_choice = st.radio("Decision", ["FOR", "AGAINST"], key=f"vote_{m['id']}")
            with v_col2:
                otp_input = st.text_input("Enter 6-Digit Depository OTP", placeholder="123456", key=f"otp_{m['id']}")
            
            if st.button(f"Submit Vote for {m['company']}", key=f"btn_{m['id']}"):
                if len(otp_input) == 6 and otp_input.isdigit():
                    st.session_state.escrow += 100
                    st.session_state.points += 10
                    st.session_state.vote_history.append({"Mandate": m['id'], "Company": m['company'], "Vote": vote_choice, "Reward": "₹100"})
                    st.success(f"🎉 Vote '{vote_choice}' recorded for {m['company']}. ₹100.00 Credited to Escrow!")
                    st.rerun()
                else:
                    st.error("Please enter a valid 6-digit numeric OTP.")

# TAB 3: TIER MATRIX
with tab3:
    st.subheader("Stewardship Tier Structure")
    df_tiers = pd.DataFrame({
        "Tier Level": ["Gamma Steward", "Beta Steward", "Alpha Steward", "Omega Steward"],
        "Governance Points": ["0 - 49 pts", "50 - 99 pts", "100 - 149 pts", "150+ pts"],
        "Voting Weight": ["1.0x", "1.2x", "1.5x", "2.0x"],
        "Escrow Multiplier": ["1.0x", "1.1x", "1.25x", "1.5x"],
        "Perks": ["Basic voting access", "Monthly governance reports", "Priority proxy representation & higher rewards", "Direct advisory access & governance board seat eligibility"]
    })
    st.table(df_tiers)

# TAB 4: LEDGER
# TAB 4: LEDGER
with tab4:
    st.subheader("Reward & Activity Ledger")

    c1, c2 = st.columns(2)

    with c1:
        st.write("### 📘 Quiz History")

        if st.session_state.quiz_history:
            quiz_df = pd.DataFrame(st.session_state.quiz_history)
            st.dataframe(quiz_df, use_container_width=True)
        else:
            st.info("No quiz records yet.")

    with c2:
        st.write("### 🗳️ Voting History")

        if st.session_state.vote_history:
            vote_df = pd.DataFrame(st.session_state.vote_history)
            st.dataframe(vote_df, use_container_width=True)
        else:
            st.info("No voting records yet.")

# TAB 5: COMPLIANCE
with tab5:
    st.subheader("Regulatory Framework & Credentials")
    st.markdown("""
    * **SEBI Registered Proxy Advisor Status** (Reg. No. INP0000XXXXX)
    * **SEBI Registered Research Analyst** under SEBI (RA) Regulations, 2014
    * **Authorized CDSL & NSDL e-Voting** Single Sign-On Gateway
    * **RBI-Compliant Escrow Disbursal** via Authorized Payment Aggregator
    * **DPDP Act, 2023 Compliant** with 256-Bit SSL Encryption
    """)

# TAB 6: FACULTY / PIPELINE SIMULATION
with tab6:
    st.subheader("🎭 How Your Vote Travels: The Journey of a Proxy Vote")
    st.caption("Walkthrough presented by distinguished JBIMS Faculty & Industry Thought Leaders.")
    
    col_f1, col_f2, col_f3 = st.columns(3)
    with col_f1:
        st.info("**Dr. Srinivasan R. Iyengar**\n\n*Director, JBIMS*\n\nStrategically connecting retail shareholders directly to annual general meetings!")
    with col_f2:
        st.info("**Dr. Balkrishna Parab**\n\n*Corporate Finance & Governance, JBIMS*\n\nEnsuring 100% DPDP Act compliance and depository verification!")
    with col_f3:
        st.info("**Prof. Chetan Parikh**\n\n*Director, Jeetay Investments*\n\nDelivering votes directly to EVSN scrutinizers while automating escrow payouts!")

    st.markdown("---")
    st.subheader("⚡ Extended Vote Transmission Pipeline Simulation")
    
    if st.button("▶️ Execute JBIMS Governance Pipeline Simulation"):
        log_box = st.empty()
        logs = []
        
        phases = [
            "⏳ [Phase 1/4] Dr. Srinivasan R. Iyengar: Capturing selection 'FOR' on EVSN 2409180042...",
            "✅ [Phase 2/4] Dr. Balkrishna Parab: Verified Demat Client ID 1208160009482156 against NSDL/CDSL database.",
            "✅ [Phase 3/4] Dr. Balkrishna Parab: 256-Bit SSL Encrypted OTP token validated.",
            "✅ [Phase 4/4] Prof. Chetan Parikh: Payload handed over to AGM Scrutinizer. Dispatched ₹100 Escrow Payout via UPI VPA."
        ]
        
        for p in phases:
            logs.append(p)
            log_box.code("\n".join(logs))
            time.sleep(1.5)
        
        st.success("✨ Simulation Complete: All 4 Governance Protocol Phases Successfully Executed!")