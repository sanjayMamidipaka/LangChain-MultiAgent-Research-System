import re

import streamlit as st

from src.pipelines.pipeline import run_research_pipeline


st.set_page_config(
    page_title="Research Desk",
    page_icon="R",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
	<style>
	@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap');

	:root {
		--ink: #1d2923;
		--muted: #64736a;
		--paper: #f4f5ef;
		--line: #d7ddd4;
		--green: #245c46;
		--coral: #c65e43;
	}
	.stApp { background: var(--paper); color: var(--ink); }
	[data-testid="stHeader"] { background: transparent; }
	.block-container { max-width: 1120px; padding-top: 2rem; padding-bottom: 4rem; }
	html, body, [class*="css"] { font-family: "DM Sans", sans-serif; letter-spacing: 0; }
	h1, h2, h3 { color: var(--ink); font-family: "Newsreader", Georgia, serif; letter-spacing: 0; }
    h1 { font-size: 2.4rem; font-weight: 500; margin: .2rem 0 .4rem; }
	h2 { font-size: 1.8rem; font-weight: 500; }
	p, label { color: var(--ink); }
	.topline {
		align-items: center; border-bottom: 1px solid var(--line); color: var(--muted);
		display: flex; font: 500 .72rem "DM Mono", monospace; justify-content: space-between;
		letter-spacing: 0; padding: 0 0 .9rem; text-transform: uppercase;
	}
	.topline span:last-child { color: var(--green); }
	.eyebrow {
		color: var(--coral); font: 500 .72rem "DM Mono", monospace;
		margin: 2rem 0 .2rem; text-transform: uppercase;
	}
	div[data-testid="stTextInput"] input {
		background: #fff; border: 1px solid var(--line); border-radius: 4px;
		color: var(--ink); min-height: 3rem;
	}
    div[data-testid="stTextInput"] input::placeholder { color: #78877e !important; opacity: 1; }
	div[data-testid="stTextInput"] input:focus { border-color: var(--green); box-shadow: 0 0 0 1px var(--green); }
    [data-testid="stForm"], [data-testid="stForm"] fieldset {
        background: transparent !important; border: 0 !important; padding: 0 !important;
    }
	div.stButton > button[kind="primary"], div[data-testid="stFormSubmitButton"] button {
		background: var(--green); border: 1px solid var(--green); border-radius: 4px;
        color: white !important; font-weight: 600; min-height: 2.8rem;
	}
    div[data-testid="stFormSubmitButton"] button * { color: white !important; }
	div.stButton > button[kind="primary"]:hover,
	div[data-testid="stFormSubmitButton"] button:hover { background: #194733; border-color: #194733; color: white; }
	div[data-testid="stTabs"] button { color: var(--muted); }
	div[data-testid="stTabs"] button[aria-selected="true"] { color: var(--green); }
	div[data-testid="stProgress"] > div > div { background: var(--green); }
	div[data-testid="stDownloadButton"] button { border-radius: 4px; }
    [data-testid="stAlert"] { background: #f7e5df !important; border: 1px solid #e5b6a7 !important; }
    [data-testid="stAlert"] p { color: var(--ink) !important; }
	.run-index { color: var(--muted); font: 500 .72rem "DM Mono", monospace; }
	</style>
	""",
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="topline"><span>Fieldnotes / Research system</span><span>Research desk &nbsp;·&nbsp; 01</span></div>',
    unsafe_allow_html=True,
)
st.markdown('<div class="eyebrow">Inquiry to evidence</div>',
            unsafe_allow_html=True)
st.title("Research Desk")

with st.form("research_form"):
    topic = st.text_input(
        "Research question",
        value=st.session_state.get("last_topic", ""),
        placeholder="e.g. How are cities adapting to extreme heat?",
    )
    submitted = st.form_submit_button("Run research", type="primary")

if submitted:
    if not topic.strip():
        st.error("Enter a research question to begin.")
    else:
        st.session_state.last_topic = topic.strip()
        st.session_state.pop("research_result", None)
        progress_bar = st.progress(0)
        progress_label = st.empty()
        stage_progress = {
            "Searching for reliable sources": 12,
            "Reading the most relevant source": 38,
            "Drafting the research report": 66,
            "Reviewing the report": 88,
        }

        def update_progress(stage: str) -> None:
            progress_bar.progress(stage_progress[stage])
            progress_label.markdown(
                f"<span class='run-index'>{stage}</span>",
                unsafe_allow_html=True,
            )

        try:
            result = run_research_pipeline(
                topic.strip(), progress_callback=update_progress)
            st.session_state.research_result = {
                "topic": topic.strip(), **result}
            progress_bar.progress(100)
            progress_label.success("Research complete")
        except Exception as error:
            progress_label.empty()
            st.error(f"The research run could not be completed: {error}")

result = st.session_state.get("research_result")
if result:
    st.divider()
    title_col, download_col = st.columns([5, 1])
    with title_col:
        st.markdown('<div class="eyebrow">Latest run</div>',
                    unsafe_allow_html=True)
        st.subheader(result["topic"])
    with download_col:
        filename = re.sub(r"[^a-z0-9]+", "-",
                          result["topic"].lower()).strip("-")
        st.download_button(
            "Download report",
            data=result["report"],
            file_name=f"{filename or 'research-report'}.md",
            mime="text/markdown",
            use_container_width=True,
        )

    report_tab, evidence_tab, review_tab = st.tabs(
        ["Report", "Evidence", "Critic review"])
    with report_tab:
        st.markdown(result["report"])
    with evidence_tab:
        st.markdown("#### Search results")
        st.markdown(result["search_results"]
                    or "No search results were returned.")
        with st.expander("Scraped source text"):
            st.write(result["scraped_content"]
                     or "No source text was extracted.")
    with review_tab:
        st.markdown(result["feedback"] or "No critic feedback was returned.")
