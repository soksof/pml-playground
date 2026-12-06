import base64
import importlib.util
import logging
import os
import random
from pathlib import Path

import streamlit as st
from llm import AVAILABLE_MODELS

logging.basicConfig(format="%(asctime)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

YEARS_DIR = Path(__file__).parent / "years"
AVAILABLE_YEARS = ["2026", "2025"]

HAU_LOGO = "https://siteresources.blob.core.windows.net/siteresourcescontainer/hauportal/media/root/settings/footer/logo.svg"
LATSIS_LOGO = "https://www.protovoulia21.gr/wp-content/uploads/2019/11/idryma-latsi-GR.png"
PHAROS_LOGO = "https://www.pharos-aifactory.eu/wp-content/uploads/2024/05/2026-PHAROS_LOGOS_SUDTITLE.png"
PROGRAM_URL = "https://www.hau.gr/el-gr/training/news/2025/11/programmatizontas-to-avrio"
PHAROS_URL = "https://www.pharos-aifactory.eu/"


def load_year(year: str) -> tuple[dict, dict]:
    """Load PROJECTS and BRANDING mappings for a given class year."""
    module_path = YEARS_DIR / year / "projects.py"
    if not module_path.exists():
        return {}, {}
    spec = importlib.util.spec_from_file_location(f"years_{year}_projects", module_path)
    if spec is None or spec.loader is None:
        return {}, {}
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, "PROJECTS", {}), getattr(module, "BRANDING", {})


def load_credentials() -> tuple[str, str, bool]:
    """Load API key and base URL from st.secrets or environment variables."""
    if "OPENAI_API_KEY" in st.secrets and "OPENAI_BASE_URL" in st.secrets:
        return st.secrets["OPENAI_API_KEY"], st.secrets["OPENAI_BASE_URL"], True

    if "LLM_CREDENTIALS" in st.secrets:
        try:
            return (
                st.secrets["LLM_CREDENTIALS"]["API_KEY"],
                st.secrets["LLM_CREDENTIALS"]["API_ENDPOINT"],
                True,
            )
        except KeyError:
            logger.warning("Secrets found under LLM_CREDENTIALS but keys are missing.")

    env_key = os.environ.get("OPENAI_API_KEY", "")
    env_url = os.environ.get("OPENAI_BASE_URL", "")
    if env_key and env_url:
        return env_key, env_url, True

    return "", "", False


def inject_styles():
    st.markdown(
        """
        <style>
        .partner-bar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 1rem;
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 0.75rem 1.25rem;
            margin-bottom: 0.9rem;
        }
        .partner-logos {
            display: flex;
            align-items: center;
            gap: 1.5rem;
            flex-wrap: wrap;
        }
        .partner-logos img {
            height: 42px;
            width: auto;
            object-fit: contain;
        }
        .hau-logo-wrap {
            background: #002B5C;
            padding: 6px 12px;
            border-radius: 8px;
            display: flex;
            align-items: center;
        }
        .partner-divider {
            width: 1px;
            height: 30px;
            background: #CBD5E1;
        }
        .program-link {
            font-size: 0.84rem;
            font-weight: 600;
            color: #002B5C !important;
            background: #E8F1FA;
            padding: 6px 12px;
            border-radius: 999px;
            text-decoration: none;
        }
        .program-link:hover {
            background: #D6E6F7;
        }
        .hero-strip {
            background: linear-gradient(135deg, #002B5C 0%, #00509E 65%, #0088CC 100%);
            border-radius: 14px;
            padding: 1.25rem 1.5rem;
            color: #FFFFFF;
            margin-bottom: 1.25rem;
        }
        .hero-strip h2 {
            margin: 0;
            font-size: 1.55rem;
            color: #FFFFFF;
            font-weight: 700;
        }
        .hero-strip p {
            margin: 0.35rem 0 0;
            font-size: 0.95rem;
            color: rgba(255, 255, 255, 0.92);
        }
        .pharos-card {
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 1rem;
            background: linear-gradient(135deg, #F8FAFC 0%, #EEF6FF 100%);
            border: 1px solid #BFDBFE;
            border-left: 5px solid #00509E;
            border-radius: 12px;
            padding: 0.9rem 1.25rem;
            margin-top: 2rem;
        }
        .pharos-left {
            display: flex;
            align-items: center;
            gap: 1rem;
            flex: 1;
            min-width: 240px;
        }
        .pharos-logo {
            height: 38px;
            max-width: 150px;
            width: auto;
            object-fit: contain;
            flex-shrink: 0;
        }
        .pharos-title {
            font-size: 0.92rem;
            font-weight: 700;
            color: #0F172A;
            margin-bottom: 0.1rem;
        }
        .pharos-text {
            font-size: 0.85rem;
            color: #334155;
            line-height: 1.4;
        }
        .pharos-pill {
            display: inline-block;
            background: #002B5C;
            color: #FFFFFF !important;
            text-decoration: none;
            font-size: 0.82rem;
            font-weight: 600;
            padding: 0.45rem 0.9rem;
            border-radius: 8px;
            white-space: nowrap;
        }
        .pharos-pill:hover {
            background: #00509E;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_header(selected_year: str, project_count: int, active_app: str | None):
    st.markdown(
        f"""
        <div class="partner-bar">
            <div class="partner-logos">
                <div class="hau-logo-wrap">
                    <img src="{HAU_LOGO}" alt="Hellenic American Union" />
                </div>
                <div class="partner-divider"></div>
                <img src="{LATSIS_LOGO}" alt="John S. Latsis Public Benefit Foundation" />
            </div>
            <a class="program-link" href="{PROGRAM_URL}" target="_blank" rel="noopener noreferrer">
                Προγραμματίζοντας το Αύριο ↗
            </a>
        </div>
        """,
        unsafe_allow_html=True,
    )

    subtitle = (
        f"Cohort {selected_year} · {project_count} Student Projects"
        + (f" · Viewing: {active_app}" if active_app else "")
    )
    st.markdown(
        f"""
        <div class="hero-strip">
            <h2>🚀 Προγραμματίζοντας το Αύριο — Student Showcase</h2>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_pharos_footer():
    st.markdown(
        f"""
        <div class="pharos-card">
            <div class="pharos-left">
                <img class="pharos-logo" src="{PHAROS_LOGO}" alt="Pharos Greek AI Factory" />
                <div>
                    <div class="pharos-title">⚡ Powered by Phos-14B-preview</div>
                    <div class="pharos-text">
                        A Greek LLM trained by two of the program's instructors at
                        <strong>ILSP / Athena R.C.</strong> for the <strong>Pharos Greek AI Factory</strong>.
                    </div>
                </div>
            </div>
            <a class="pharos-pill" href="{PHAROS_URL}" target="_blank" rel="noopener noreferrer">
                Pharos AI Factory ↗
            </a>
        </div>
        """,
        unsafe_allow_html=True,
    )


def main():
    st.set_page_config(
        page_title="Προγραμματίζοντας το Αύριο | Student Projects",
        page_icon="🚀",
        layout="wide",
    )
    inject_styles()

    actual_api_key, actual_endpoint, credentials_loaded = load_credentials()

    with st.sidebar:
        selected_year = st.selectbox("Cohort Year", AVAILABLE_YEARS, index=0)
        project_modules, branding = load_year(selected_year)
        project_names = list(project_modules.keys())

        # Optional per-year branding from projects.py
        st.subheader(branding.get("title", f"PML {selected_year}"))
        logo_file = branding.get("logo")
        target_url = branding.get("url")
        if logo_file:
            logo_path = Path(logo_file)
            if logo_path.exists():
                try:
                    encoded = base64.b64encode(logo_path.read_bytes()).decode()
                    img_tag = f'<img src="data:image/jpeg;base64,{encoded}" width="140" style="margin: 6px 0;">'
                    if target_url:
                        st.markdown(f'<a href="{target_url}" target="_blank">{img_tag}</a>', unsafe_allow_html=True)
                    else:
                        st.markdown(img_tag, unsafe_allow_html=True)
                except Exception as e:
                    logger.error(f"Failed to process logo image: {e}")

        st.divider()

        # App selector + Random Demo button
        st.subheader("Student Projects")
        radio_key = f"selected_app_{selected_year}"
        if project_names:
            if len(project_names) > 1:
                if st.button("🎲 Random Project", use_container_width=True):
                    current = st.session_state.get(radio_key)
                    choices = [n for n in project_names if n != current] or project_names
                    st.session_state[radio_key] = random.choice(choices)
            selection = st.radio(
                "Available Apps:",
                project_names,
                key=radio_key,
                label_visibility="collapsed",
            )
        else:
            selection = None
            st.info(f"No projects available for {selected_year} yet.")

        st.divider()

        # --- CONFIGURATION (Expandable) ---
        with st.expander("Configuration", expanded=not credentials_loaded):
            st.selectbox(
                "Select Model",
                AVAILABLE_MODELS,
                key="selected_model",
            )

            if credentials_loaded:
                st.success("Credentials loaded from Secrets.")
            else:
                st.info("Running in manual mode.")

            key_for_display = "••••••••••••••••" if credentials_loaded else ""
            endpoint_for_display = actual_endpoint if credentials_loaded else ""

            api_key_input = st.text_input(
                "LLM API Key",
                value=key_for_display,
                type="password",
                disabled=credentials_loaded,
                help="Loaded from st.secrets" if credentials_loaded else "Enter key",
            )

            endpoint_input = st.text_input(
                "LLM Endpoint URL",
                value=endpoint_for_display,
                disabled=credentials_loaded,
                help="Loaded from st.secrets" if credentials_loaded else "Enter endpoint",
            )

    final_key = actual_api_key if credentials_loaded else api_key_input
    final_endpoint = actual_endpoint if credentials_loaded else endpoint_input

    # --- MAIN AREA ---
    render_header(selected_year, len(project_names), selection)

    if selection and selection in project_modules:
        try:
            project_modules[selection](final_key, final_endpoint)
        except Exception as e:
            st.error(f"An error occurred while running '{selection}': {e}")
    elif not project_modules:
        st.info(f"No student projects have been added for {selected_year} yet.")

    render_pharos_footer()


if __name__ == "__main__":
    main()
