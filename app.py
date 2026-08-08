import streamlit as st
from pipeline import run_research_pipeline

st.set_page_config(page_title="Multi-Agent Research System", page_icon="🔎", layout="wide")

st.title("🔎 Multi-Agent Research System")
st.caption("Search → Read → Write → Critique, powered by your agent pipeline")

# Keep results across reruns
if "state" not in st.session_state:
    st.session_state.state = None

with st.form("research_form"):
    topic = st.text_input("Enter a research topic", placeholder="e.g. Latest advances in solid-state batteries")
    submitted = st.form_submit_button("Run Research Pipeline", use_container_width=True)

if submitted:
    if not topic.strip():
        st.warning("Please enter a topic before running the pipeline.")
    else:
        progress_placeholder = st.empty()
        with st.spinner("Running multi-agent pipeline... this may take a minute."):
            try:
                progress_placeholder.info("Step 1/4: Search agent gathering information...")
                state = run_research_pipeline(topic)
                st.session_state.state = state
                progress_placeholder.empty()
                st.success("Pipeline completed successfully!")
            except Exception as e:
                progress_placeholder.empty()
                st.error(f"Pipeline failed: {e}")

state = st.session_state.state

if state:
    tab1, tab2, tab3, tab4 = st.tabs(
        ["📝 Final Report", "🧐 Critic Feedback", "🔍 Search Results", "📄 Scraped Content"]
    )

    with tab1:
        st.subheader("Final Report")
        st.markdown(state.get("report", "No report generated."))
        st.download_button(
            "Download Report (.md)",
            data=str(state.get("report", "")),
            file_name="research_report.md",
            mime="text/markdown",
        )

    with tab2:
        st.subheader("Critic Feedback")
        st.markdown(state.get("feedback", "No feedback generated."))

    with tab3:
        st.subheader("Raw Search Results")
        st.text_area("Search Results", value=state.get("search_results", ""), height=400)

    with tab4:
        st.subheader("Scraped Content")
        st.text_area("Scraped Content", value=state.get("scraped_content", ""), height=400)
else:
    st.info("Enter a topic above and click **Run Research Pipeline** to get started.")