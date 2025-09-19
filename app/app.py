import streamlit as st
import json

# Sample failing log
sample_failure_log = """[Pipeline] Start of Pipeline
[Pipeline] node
Running on Jenkins in /var/lib/jenkins/workspace/demo-pipeline
[Pipeline] {
[Pipeline] stage
[Pipeline] { (Build)
+ bash jenkins_demo/project/build.sh
Starting demo build...
Installing dependencies...
/bin/sh: 1: pip: not found
pip: error: unknown command 'instal'
Build step 'Execute shell' marked build as failure
Finished: FAILURE"""

# Success log after auto-heal
sample_success_log = """[Pipeline] Start of Pipeline
[Pipeline] node
Running on Jenkins in /var/lib/jenkins/workspace/demo-pipeline
[Pipeline] {
[Pipeline] stage
[Pipeline] { (Build)
+ bash jenkins_demo/project/build.sh
Starting demo build...
Installing dependencies...
Requirement already satisfied: streamlit in /usr/local/lib/python3.9/site-packages
Running unit tests...
All tests passed.
Finished: SUCCESS"""

def explain_failure(log_text: str):
    reasons = []
    fixes = []
    if "instal" in log_text:
        reasons.append("Typo detected: 'pip instal' should be 'pip install'.")
        fixes.append({
            "file": "jenkins_demo/project/build.sh",
            "search": "pip instal ",
            "replace": "pip install ",
            "why": "Corrects the pip command typo."
        })
    if not reasons:
        reasons.append("General build failure detected. Check dependencies and environment.")
    return {
        "summary": " ; ".join(reasons),
        "fixes": fixes
    }

st.title("CI/CD AI CoPilot – Hackathon Demo")
st.write("Demo of **AI-powered self-healing pipelines**.")

if "logs" not in st.session_state:
    st.session_state["logs"] = None
if "explain" not in st.session_state:
    st.session_state["explain"] = None

if st.button("Fetch last build logs"):
    st.session_state["logs"] = sample_failure_log
    st.code(sample_failure_log, language="bash")

if st.button("Explain & suggest fix"):
    logs = st.session_state.get("logs")
    if not logs:
        st.error("Fetch logs first.")
    else:
        result = explain_failure(logs)
        st.session_state["explain"] = result
        st.subheader("Explanation")
        st.write(result["summary"])
        st.subheader("Suggested Fixes")
        st.json(result["fixes"])

if st.button("Apply auto-heal & re-run"):
    if not st.session_state.get("explain"):
        st.error("Run 'Explain & suggest fix' first.")
    else:
        st.success("Applied 1 fix: pip instal → pip install")
        st.code(sample_success_log, language="bash")
