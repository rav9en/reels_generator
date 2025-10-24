# Automated Social Media Poster

A Streamlit application that extracts YouTube video transcripts and helps create social media content.

## Features

- 🎬 YouTube URL input with automatic video ID extraction
- 📝 Automatic transcript extraction using `youtube-transcript-api`
- 📋 Scrollable transcript display with easy copy functionality
- ✍️ Short video content input field for manual entry
- ⚡ Loading states and comprehensive error handling
- 🎨 Clean black & white minimalist design
- 🚀 Simple, single-file Python application

## Tech Stack

- **Framework**: Streamlit
- **Language**: Python 3.8+
- **Transcript API**: youtube-transcript-api

## Getting Started

### Prerequisites

- Python 3.8 or higher installed
- pip (Python package manager)

### Installation

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Application

Run the Streamlit app:
```bash
streamlit run app.py
```

The application will automatically open in your default browser at `http://localhost:8501`

## Usage

1. **Enter YouTube URL**: Paste a YouTube video URL or video ID
   - Supported formats:
     - `https://www.youtube.com/watch?v=VIDEO_ID`
     - `https://youtu.be/VIDEO_ID`
     - Direct video ID: `VIDEO_ID`

2. **Click "Get Transcript"**: The app will fetch the transcript

3. **View Transcript**: Scroll through the generated transcript in the text area

4. **Copy Transcript**: Select the text and press Ctrl+C (Cmd+C on Mac)

5. **Add Video Content**: Fill in the short video content field manually

## Project Structure

```
Automated_Social_Media_Controller/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## Dependencies

- `streamlit>=1.30.0` - Web application framework
- `youtube-transcript-api>=0.6.2` - YouTube transcript fetching

## Deployment

### Streamlit Cloud (Free & Easy)

1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io/)
3. Sign in with GitHub
4. Deploy your app with one click

### Other Platforms

- **Railway**: Supports Python apps with automatic deployment
- **Render**: Free tier available for Python apps
- **Heroku**: Classic platform with Python support
- **PythonAnywhere**: Python-specific hosting

## Notes

- Videos must have captions/subtitles enabled to extract transcripts
- The transcript API supports multiple languages based on available captions
- Automatically generated captions are supported

## Troubleshooting

### No transcript found
- Ensure the video has captions enabled
- Try a different video
- Check if the video ID is correct

### Installation issues
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Then install requirements
pip install -r requirements.txt
```

## License

This project is for educational purposes.
