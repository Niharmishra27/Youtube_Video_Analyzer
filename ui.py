
import streamlit as st
import re
from urllib.parse import urlparse, parse_qs
from yt_analyzer import build_youtube_agent

st.set_page_config(
    page_title="Vidscope AI | YouTube Intelligence",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080B18 0%, #10152A 55%, #0B1020 100%);
    color: #F8FAFC;
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.brand {
    font-size: 27px;
    font-weight: 800;
    letter-spacing: 1px;
    color: #FFFFFF;
}

.brand span {
    color: #A78BFA;
}

.hero-title {
    font-size: clamp(38px, 5vw, 58px);
    font-weight: 850;
    text-align: center;
    line-height: 1.15;
    margin-top: 65px;
    color: #FFFFFF;
}

.hero-gradient {
    background: linear-gradient(90deg, #A78BFA, #60A5FA);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-subtitle {
    text-align: center;
    color: #A1A9C0;
    font-size: 17px;
    margin: 18px 0 35px 0;
}

.stTextInput input {
    background: #171D32 !important;
    color: white !important;
    border: 1px solid #343D5C !important;
    border-radius: 12px !important;
    padding: 15px !important;
}

.stTextInput input:focus {
    border-color: #9270F5 !important;
    box-shadow: 0 0 0 1px #9270F5 !important;
}

.stButton button {
    width: 100%;
    height: 50px;
    border: none;
    border-radius: 12px;
    background: linear-gradient(90deg, #7652D6, #4F75DC);
    color: white;
    font-size: 16px;
    font-weight: 700;
    transition: 0.3s;
}

.stButton button:hover {
    border: none;
    background: linear-gradient(90deg, #8B68ED, #638BFA);
    transform: translateY(-2px);
}

.feature-card {
    background: rgba(27, 34, 57, 0.85);
    border: 1px solid #303956;
    border-radius: 16px;
    padding: 23px 15px;
    text-align: center;
    min-height: 145px;
}

.feature-icon {
    font-size: 29px;
    margin-bottom: 10px;
}

.feature-title {
    color: white;
    font-size: 16px;
    font-weight: 700;
}

.feature-desc {
    color: #9CA6BF;
    font-size: 13px;
    margin-top: 7px;
}

.section-title {
    font-size: 23px;
    font-weight: 750;
    color: white;
    margin-bottom: 15px;
}

.footer {
    text-align: center;
    color: #77819C;
    font-size: 13px;
    margin-top: 55px;
    padding: 20px;
    border-top: 1px solid #252D45;
}

.footer span {
    color: #A78BFA;
}

.stDownloadButton button {
    border: 1px solid #7056C9;
    background: #211C3B;
    color: white;
    border-radius: 10px;
    font-weight: 600;
}

.stDownloadButton button:hover {
    border-color: #A78BFA;
    color: white;
}
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def get_agent():
    return build_youtube_agent()


agent = get_agent()


def get_video_id(url):
    try:
        parsed = urlparse(url.strip())

        if parsed.hostname in ["youtu.be", "www.youtu.be"]:
            video_id = parsed.path.lstrip("/")

        elif parsed.hostname in [
            "youtube.com",
            "www.youtube.com",
            "m.youtube.com",
            "music.youtube.com"
        ]:
            if parsed.path == "/watch":
                video_id = parse_qs(parsed.query).get("v", [None])[0]

            elif parsed.path.startswith(("/embed/", "/shorts/")):
                video_id = parsed.path.split("/")[2]

            else:
                return None
        else:
            return None

        if video_id and re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id):
            return video_id

        return None

    except Exception:
        return None


header_left, header_right = st.columns([3, 1])

with header_left:
    st.markdown(
        '<div class="brand">🎬 VIDSCOPE <span>AI</span></div>',
        unsafe_allow_html=True
    )

with header_right:
    st.markdown(
        '<div style="text-align:right; padding-top:8px; color:#A78BFA;">'
        '✦ AI POWERED</div>',
        unsafe_allow_html=True
    )


st.markdown("""
<div class="hero-title">
    Understand Every Video.<br>
    <span class="hero-gradient">In Minutes.</span>
</div>

<div class="hero-subtitle">
    Transform YouTube videos into intelligent summaries,
    key insights and meaningful timestamps.
</div>
""", unsafe_allow_html=True)


st.markdown(
    '<div style="color:#C4B5FD;font-weight:700;font-size:14px;'
    'margin-bottom:8px;">🔗 PASTE YOUR YOUTUBE VIDEO LINK</div>',
    unsafe_allow_html=True
)

video_url = st.text_input(
    "YouTube URL",
    placeholder="https://www.youtube.com/watch?v=...",
    label_visibility="collapsed"
)

analyze_button = st.button(
    "✦  Analyze Video",
    use_container_width=True
)


st.write("")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🧠</div>
        <div class="feature-title">AI Summary</div>
        <div class="feature-desc">
            Understand the entire video quickly.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">⏱️</div>
        <div class="feature-title">Smart Chapters</div>
        <div class="feature-desc">
            Find important moments and timestamps.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">💡</div>
        <div class="feature-title">Key Insights</div>
        <div class="feature-desc">
            Extract useful ideas and takeaways.
        </div>
    </div>
    """, unsafe_allow_html=True)


if analyze_button:

    video_id = get_video_id(video_url)

    if not video_url.strip():
        st.warning("Please enter a YouTube video URL.")

    elif not video_id:
        st.error("Please enter a valid YouTube video URL.")

    else:
        st.divider()

        st.markdown(
            '<div class="section-title">🎬 Video Preview</div>',
            unsafe_allow_html=True
        )

        preview_col, info_col = st.columns([1, 1.5])

        with preview_col:
            thumbnail_url = (
                f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg"
            )
            st.image(thumbnail_url, use_container_width=True)

        with info_col:
            st.markdown("### Ready for analysis")
            st.markdown(
                "Your video will be processed using our AI-powered "
                "YouTube analysis agent."
            )
            st.markdown(
                "[▶ Open original YouTube video]("
                + video_url.strip() + ")"
            )

        st.divider()

        st.markdown(
            '<div class="section-title">✨ AI Analysis Report</div>',
            unsafe_allow_html=True
        )

        output = st.empty()
        full_response = ""

        try:
            with st.spinner(
                "🧠 Gemini is analyzing your video. "
                "This may take a little time..."
            ):

                response = agent.run(
                    f"""
                    Analyze this YouTube video: {video_url}

                    Provide:
                    1. Video overview
                    2. Main topics and themes
                    3. Important timestamps with detailed summaries
                    4. Key learning points
                    5. Final takeaways

                    Keep the analysis organized, accurate and concise.
                    """,
                    stream=True
                )

                for chunk in response:
                    content = getattr(chunk, "content", None)

                    if isinstance(content, str) and content:
                        full_response += content
                        output.markdown(full_response)

            if full_response:
                st.success("Video analysis completed successfully!")

                st.download_button(
                    label="⬇ Download Analysis Report",
                    data=full_response,
                    file_name=f"vidscope_analysis_{video_id}.md",
                    mime="text/markdown",
                    use_container_width=True
                )

            else:
                st.warning(
                    "No analysis content was generated. "
                    "Please try again."
                )

        except Exception as e:
            st.error("Unable to analyze the video.")
            st.warning(
                "This may be due to a temporary Gemini API issue, "
                "transcript retrieval failure, or network problem."
            )
            st.code(str(e))


st.markdown("""
<div class="footer">
    Built with <span>♥</span> using Agno, Google Gemini & YouTubeTools
    <br><br>
    VIDSCOPE AI · Intelligent Video Analysis
</div>
""", unsafe_allow_html=True)
