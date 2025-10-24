"""
Automated Social Media Poster
A Streamlit application to extract YouTube transcripts and create social media content
"""

import streamlit as st
import re
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable,
)


# Page configuration
st.set_page_config(
    page_title="Automated Social Media Poster",
    page_icon="🎬",
    layout="centered",
)


# Custom CSS for black and white theme with better visibility
st.markdown("""
    <style>
    /* Import better fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    /* Main background and base styling */
    .stApp {
        background-color: #ffffff;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Main title - large and bold */
    h1 {
        color: #000000 !important;
        font-weight: 800 !important;
        font-size: 3rem !important;
        text-align: center;
        padding-bottom: 2rem;
        margin-top: 1rem;
        letter-spacing: -0.02em;
    }

    /* Subheaders - darker and bolder */
    h2 {
        color: #000000 !important;
        font-weight: 700 !important;
        font-size: 1.8rem !important;
        margin-top: 1.5rem !important;
        margin-bottom: 1rem !important;
    }

    h3 {
        color: #000000 !important;
        font-weight: 600 !important;
        font-size: 1.3rem !important;
    }

    /* Input labels - make them visible and bold */
    .stTextInput > label, .stTextArea > label {
        color: #000000 !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        margin-bottom: 0.5rem !important;
    }

    /* Input boxes - darker borders and better styling */
    .stTextInput input {
        background-color: #ffffff !important;
        border: 2px solid #333333 !important;
        border-radius: 8px;
        font-size: 1rem !important;
        padding: 0.75rem !important;
        color: #000000 !important;
    }

    .stTextInput input:focus {
        border-color: #000000 !important;
        box-shadow: 0 0 0 2px rgba(0, 0, 0, 0.1) !important;
    }

    /* Text areas - darker borders */
    .stTextArea textarea {
        background-color: #ffffff !important;
        border: 2px solid #333333 !important;
        border-radius: 8px;
        font-size: 1rem !important;
        color: #000000 !important;
        line-height: 1.6 !important;
    }

    .stTextArea textarea:focus {
        border-color: #000000 !important;
        box-shadow: 0 0 0 2px rgba(0, 0, 0, 0.1) !important;
    }

    /* Buttons - larger and more prominent */
    .stButton button {
        background-color: #000000 !important;
        color: white !important;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2.5rem !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        transition: all 0.3s ease;
        margin-top: 0.5rem;
    }

    .stButton button:hover {
        background-color: #333333 !important;
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2) !important;
    }

    /* Success message - green styling */
    .stSuccess {
        background-color: #d4edda !important;
        border: 2px solid #28a745 !important;
        border-radius: 8px !important;
        padding: 1rem !important;
    }

    .stSuccess > div, .stSuccess p, .stSuccess * {
        color: #155724 !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
    }

    /* Info box - green styling (changed from blue) */
    .stInfo {
        background-color: #d4edda !important;
        border: 2px solid #28a745 !important;
        border-radius: 8px !important;
        padding: 1rem !important;
    }

    .stInfo > div, .stInfo p, .stInfo * {
        color: #155724 !important;
        font-weight: 500 !important;
        font-size: 1rem !important;
    }

    /* Streamlit alert component - broad targeting */
    [data-testid="stAlert"] {
        border-radius: 8px !important;
        padding: 1rem !important;
    }

    /* Error message styling */
    .stError, .stException {
        background-color: #ffebee !important;
        border: 2px solid #ef5350 !important;
        border-radius: 8px !important;
    }

    .stError *, .stException * {
        color: #c62828 !important;
        font-weight: 600 !important;
    }

    /* Caption text - darker */
    .stCaption {
        color: #424242 !important;
        font-size: 0.95rem !important;
        font-weight: 500 !important;
    }

    /* Markdown text - ensure visibility */
    .stMarkdown {
        color: #000000 !important;
    }

    /* Horizontal rule - visible */
    hr {
        border-top: 2px solid #e0e0e0 !important;
        margin: 2rem 0 !important;
    }

    /* Spinner text */
    .stSpinner > div {
        color: #000000 !important;
        font-weight: 600 !important;
    }
    </style>
""", unsafe_allow_html=True)


def extract_video_id(url):
    """Extract YouTube video ID from URL"""
    patterns = [
        r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)',
        r'^([a-zA-Z0-9_-]{11})$'  # Direct video ID
    ]

    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)

    return None


def fetch_transcript(video_id):
    """Fetch transcript for a given YouTube video ID"""
    try:
        # Create YouTubeTranscriptApi instance
        ytt_api = YouTubeTranscriptApi()

        # Fetch transcript using new API
        fetched_transcript = ytt_api.fetch(video_id)

        # Combine all transcript text from snippets
        full_transcript = ' '.join([snippet.text for snippet in fetched_transcript])

        return {
            'success': True,
            'transcript': full_transcript,
            'item_count': len(fetched_transcript)
        }

    except TranscriptsDisabled:
        return {
            'success': False,
            'error': 'Transcripts are disabled for this video.'
        }

    except NoTranscriptFound:
        return {
            'success': False,
            'error': 'No transcript found for this video. Make sure captions are available.'
        }

    except VideoUnavailable:
        return {
            'success': False,
            'error': 'This video is unavailable.'
        }

    except Exception as e:
        return {
            'success': False,
            'error': f'An error occurred: {str(e)}'
        }


# Main app
def main():
    # Title
    st.title("Automated Social Media Poster")

    # YouTube URL input section
    st.subheader("YouTube Transcript Extractor")

    youtube_url = st.text_input(
        "Enter YouTube URL",
        placeholder="https://www.youtube.com/watch?v=...",
        help="Paste the full YouTube URL or just the video ID"
    )

    # Button to fetch transcript
    if st.button("Get Transcript", type="primary"):
        if not youtube_url:
            st.error("Please enter a YouTube URL")
        else:
            # Extract video ID
            video_id = extract_video_id(youtube_url)

            if not video_id:
                st.error("Invalid YouTube URL. Please check and try again.")
            else:
                # Show progress
                with st.spinner("Processing YouTube transcript..."):
                    result = fetch_transcript(video_id)

                if result['success']:
                    # Store transcript in session state
                    st.session_state['transcript'] = result['transcript']
                    st.session_state['video_id'] = video_id
                    # Custom green success message
                    st.markdown(f"""
                        <div style="background-color: #d4edda; border: 2px solid #28a745; border-radius: 8px; padding: 1rem; margin: 1rem 0;">
                            <p style="color: #155724; font-weight: 600; font-size: 1rem; margin: 0;">✓ Transcript fetched successfully! ({result['item_count']} segments)</p>
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error(result['error'])

    # Display transcript if available
    if 'transcript' in st.session_state and st.session_state['transcript']:
        st.markdown("---")

        # Transcript display section
        st.subheader("Generated Transcript")

        transcript_text = st.text_area(
            "Transcript",
            value=st.session_state['transcript'],
            height=300,
            help="Scroll to read the full transcript. You can select and copy the text.",
            label_visibility="collapsed"
        )

        # Copy button info - custom green info message
        st.markdown("""
            <div style="background-color: #d4edda; border: 2px solid #28a745; border-radius: 8px; padding: 1rem; margin: 1rem 0;">
                <p style="color: #155724; font-weight: 500; font-size: 1rem; margin: 0;">💡 Select the text above and press Ctrl+C (or Cmd+C on Mac) to copy</p>
            </div>
        """, unsafe_allow_html=True)

        # Character count
        st.caption(f"📊 {len(st.session_state['transcript'])} characters")

        st.markdown("---")

        # Video content input section
        st.subheader("Short Video Content")
        st.caption("Fill in the content for your short video post")

        video_content = st.text_area(
            "Video Content",
            placeholder="Enter your short video content here...",
            height=150,
            help="Manually enter the content for your social media post",
            label_visibility="collapsed"
        )

        # Character count for video content
        if video_content:
            st.caption(f"📊 {len(video_content)} characters")


if __name__ == "__main__":
    main()
