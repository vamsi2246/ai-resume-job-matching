import streamlit as st
import requests

# Configure page
st.set_page_config(page_title="AI Resume Job Matcher", page_icon="💼", layout="centered")

# Custom CSS for better UI
st.markdown("""
<style>
    .job-card {
        background-color: #1e1e1e;
        padding: 20px;
        border-radius: 10px;
        margin-bottom: 20px;
        color: white;
        border: 1px solid #333;
    }
    .job-title {
        font-size: 20px;
        font-weight: bold;
        color: #4CAF50;
        margin-bottom: 5px;
    }
    .job-desc {
        font-size: 14px;
        color: #ddd;
    }
    .job-score {
        font-size: 12px;
        background-color: #4CAF50;
        color: white;
        padding: 5px 8px;
        border-radius: 5px;
        font-weight: bold;
        float: right;
    }
</style>
""", unsafe_allow_html=True)

st.title("💼 AI Resume – Job Matching System")
st.write("Find the best tech jobs based on your resume using Semantic Search & Endee Vector Database.")

# Resume input
resume_text = st.text_area("Paste your resume here:", height=300, placeholder="E.g., Python developer with experience in machine learning and APIs...")

if st.button("Find Matching Jobs", type="primary", use_container_width=True):
    if not resume_text.strip():
        st.warning("Please paste your resume to get matches.")
    else:
        with st.spinner("Analyzing resume and searching vector database..."):
            try:
                # Assuming backend is running on localhost:8000
                response = requests.post(
                    "http://127.0.0.1:8000/match-resume",
                    json={"resume_text": resume_text}
                )
                
                if response.status_code == 200:
                    matches = response.json().get("matches", [])
                    if matches:
                        st.subheader("Top Matching Jobs:")
                        for job in matches:
                            # Parse similarity score for display
                            score = float(job.get('similarity_score', 0))
                            st.markdown(f"""
                            <div class="job-card">
                                <span class="job-score">Match: {score:.3f}</span>
                                <div class="job-title">{job.get('title', 'Unknown')}</div>
                                <div class="job-desc">{job.get('description', '')}</div>
                            </div>
                            """, unsafe_allow_html=True)
                    else:
                        st.info("No matching jobs found.")
                else:
                    st.error(f"Error from backend: {response.text}")
            except Exception as e:
                st.error(f"Failed to connect to the backend server. Is it running? Error: {e}")
