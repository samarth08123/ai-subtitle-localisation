
import streamlit as st
import json
import re
from groq import Groq
from anthropic import Anthropic

st.set_page_config(
    page_title="AI Subtitle Studio",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI Subtitle & Localisation Studio")
st.write("Generate timed subtitles and translate them into Hindi and Marathi.")
st.info("Upload a short video. Please review the transcript and translations.")

# CHRISTMAS WINTER DESIGN
st.markdown("""
<style>
/* Main winter background */
.stApp {
    background: linear-gradient(
        135deg,
        #f4f8fc 0%,
        #e8f1fa 50%,
        #f8fbff 100%
    );
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1100px;
}

/* Main heading */
h1 {
    color: #173653 !important;
    font-weight: 750 !important;
}

/* Section headings */
h2, h3 {
    color: #244e70 !important;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(90deg, #173f63, #2877a5);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.55rem 1rem;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #102d49;
    color: white;
    border: none;
    transform: translateY(-2px);
}

/* Upload box */
[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.75);
    border: 1px dashed #8baec9;
    border-radius: 14px;
    padding: 12px;
}

/* Information and result boxes */
[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Subtle falling snow */
.snowfall {
    position: fixed;
    top: -50px;
    left: 0;
    width: 100%;
    pointer-events: none;
    z-index: 999999;
    color: #8eb8d5;
    opacity: 0.55;
    font-size: 20px;
    letter-spacing: 45px;
    white-space: nowrap;
    animation: snowfall 18s linear infinite;
}

@keyframes snowfall {
    0% {
        transform: translateY(-50px);
    }
    100% {
        transform: translateY(110vh);
    }
}
</style>

<div class="snowfall">
❄　　 ❄　　 ❄　　 ❄　　 ❄　　 ❄
</div>
""", unsafe_allow_html=True)

# Secure API keys
try:
    groq_key = st.secrets["GROQ_API_KEY"]
    claude_key = st.secrets["ANTHROPIC_API_KEY"]
except Exception:
    st.error("API keys are missing. Check Streamlit Secrets.")
    st.stop()

video = st.file_uploader(
    "Upload your video",
    type=["mp4", "mpeg", "mpga", "webm"]
)

source_language = st.selectbox(
    "Spoken language",
    ["Auto detect", "English", "Hindi", "Marathi"]
)


def make_srt(rows, language):
    output = []

    for i, row in enumerate(rows, 1):
        start = max(0, float(row["start"]))
        end = max(start + 0.1, float(row["end"]))

        def stamp(seconds):
            hours = int(seconds // 3600)
            minutes = int((seconds % 3600) // 60)
            secs = int(seconds % 60)
            millis = int((seconds - int(seconds)) * 1000)
            return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"

        output.append(
            f"{i}\n{stamp(start)} --> {stamp(end)}\n{row[language]}\n"
        )

    return "\n".join(output)


if st.button("Generate subtitles", type="primary"):

    if not video:
        st.error("Please upload a video.")
        st.stop()

    try:
        # STEP 1: Audio transcription
        with st.spinner("Step 1/3: Listening to the video..."):

            groq = Groq(api_key=groq_key)

            language_codes = {
                "English": "en",
                "Hindi": "hi",
                "Marathi": "mr"
            }

            options = {
                "file": (video.name, video.getvalue()),
                "model": "whisper-large-v3",
                "response_format": "verbose_json",
                "timestamp_granularities": ["segment"]
            }

            if source_language in language_codes:
                options["language"] = language_codes[source_language]

            transcript = groq.audio.transcriptions.create(**options)

            segments = []

            for i, seg in enumerate(transcript.segments, 1):

                if isinstance(seg, dict):
                    start = seg.get("start", 0)
                    end = seg.get("end", 0)
                    original_text = seg.get("text", "")
                else:
                    start = seg.start
                    end = seg.end
                    original_text = seg.text

                segments.append({
                    "id": i,
                    "start": float(start),
                    "end": float(end),
                    "text": str(original_text).strip()
                })

            if not segments:
                st.error("No speech segments were detected.")
                st.stop()

        # STEP 2: Hindi and Marathi translation
        with st.spinner("Step 2/3: Translating into Hindi and Marathi..."):

            claude = Anthropic(
                api_key=claude_key,
                base_url="https://builders.strideschool.ai/ai-api/access"
            )

            prompt_data = [
                {"id": s["id"], "text": s["text"]}
                for s in segments
            ]

            response = claude.messages.create(
                model="claude-haiku-5-5",
                max_tokens=8000,
                messages=[{
                    "role": "user",
                    "content": f"""
Translate these subtitle segments into natural Hindi and Marathi.

Rules:
- Preserve the original meaning.
- Use natural everyday expressions and idioms.
- Keep translations concise.
- Flag uncertain translations for human review.
- Return ONLY valid JSON in this format:

{{
  "translations": [
    {{
      "id": 1,
      "hi": "Hindi translation",
      "mr": "Marathi translation",
      "uncertain_hi": false,
      "uncertain_mr": false,
      "reason": ""
    }}
  ]
}}

Segments:
{json.dumps(prompt_data, ensure_ascii=False)}
"""
                }]
            )

            # Read text blocks only; ignore thinking blocks
            text_blocks = [
                block.text
                for block in response.content
                if block.type == "text"
            ]

            if not text_blocks:
                raise ValueError("Claude returned no text response.")

            answer = "\n".join(text_blocks)

            answer = re.sub(
                r"^```(?:json)?\s*|\s*```$",
                "",
                answer.strip()
            )

            translated = json.loads(answer)["translations"]

            translation_map = {
                item["id"]: item for item in translated
            }

            results = []

            for seg in segments:
                item = translation_map.get(seg["id"], {})

                results.append({
                    **seg,
                    "hi": item.get("hi", ""),
                    "mr": item.get("mr", ""),
                    "uncertain_hi": item.get("uncertain_hi", True),
                    "uncertain_mr": item.get("uncertain_mr", True),
                    "reason": item.get(
                        "reason",
                        "Translation needs review."
                    )
                })

        # STEP 3: Reading speed validation
        with st.spinner("Step 3/3: Checking reading speed..."):

            for row in results:
                duration = max(row["end"] - row["start"], 0.1)

                for lang in ["hi", "mr"]:
                    text = row[lang]
                    cps = len(text) / duration

                    row[f"{lang}_cps"] = round(cps, 1)
                    row[f"{lang}_speed_warning"] = cps > 17
                    row[f"{lang}_length_warning"] = len(text) > 42

        # DISPLAY RESULTS
        st.success("Subtitles generated successfully!")

        st.subheader("Original transcript")
        st.write(transcript.text)

        st.subheader("Hindi and Marathi subtitles")

        for row in results:

            with st.expander(
                f"Subtitle {row['id']} — {row['start']:.1f}s"
            ):
                st.write("**Original:**", row["text"])
                st.write("**Hindi:**", row["hi"])
                st.write("**Marathi:**", row["mr"])

                if row["uncertain_hi"] or row["uncertain_mr"]:
                    st.warning(
                        "Translation needs review: " + row["reason"]
                    )

                if row["hi_speed_warning"] or row["mr_speed_warning"]:
                    st.warning(
                        "Reading speed exceeds 17 characters per second."
                    )

                if row["hi_length_warning"] or row["mr_length_warning"]:
                    st.warning(
                        "Subtitle line exceeds 42 characters."
                    )

        # DOWNLOAD FILES
        st.subheader("Download subtitle files")

        st.download_button(
            "⬇️ Download Hindi SRT",
            make_srt(results, "hi"),
            file_name="hindi_subtitles.srt",
            mime="text/plain"
        )

        st.download_button(
            "⬇️ Download Marathi SRT",
            make_srt(results, "mr"),
            file_name="marathi_subtitles.srt",
            mime="text/plain"
        )

    except Exception as e:
        st.error(f"Something went wrong: {e}")
        st.info("Check the API connection, video and available credits.")
