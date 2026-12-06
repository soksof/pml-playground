import streamlit as st

HAU_LOGO = "https://siteresources.blob.core.windows.net/siteresourcescontainer/hauportal/media/root/settings/footer/logo.svg"
LATSIS_LOGO = "https://www.protovoulia21.gr/wp-content/uploads/2019/11/idryma-latsi-GR.png"

def render_partner_bar():
    st.markdown(f"""
    <style>
    .partner-bar {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 1.5rem;
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 0.9rem 1.5rem;
        margin-bottom: 1rem;
    }}
    .partner-logos {{
        display: flex;
        align-items: center;
        gap: 1.75rem;
        flex-wrap: wrap;
    }}
    .partner-logos img {{
        height: 46px;
        width: auto;
        object-fit: contain;
    }}
    .hau-logo-wrap {{
        background: #002B5C;
        padding: 6px 12px;
        border-radius: 8px;
        display: flex;
        align-items: center;
    }}
    .partner-divider {{
        width: 1px;
        height: 34px;
        background: #CBD5E1;
    }}
    .program-badge {{
        font-size: 0.85rem;
        font-weight: 600;
        color: #002B5C;
        background: #E8F1FA;
        padding: 6px 12px;
        border-radius: 999px;
    }}
    </style>

    <div class="partner-bar">
        <div class="partner-logos">
            <div class="hau-logo-wrap">
                <img src="{HAU_LOGO}" alt="Hellenic American Union" />
            </div>
            <div class="partner-divider"></div>
            <img src="{LATSIS_LOGO}" alt="John S. Latsis Public Benefit Foundation" />
        </div>
        <div class="program-badge">Προγραμματίζοντας το Αύριο · 2nd Year</div>
    </div>
    """, unsafe_allow_html=True)
