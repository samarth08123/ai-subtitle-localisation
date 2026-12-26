
import streamlit as st
import json
import re
from groq import Groq
from anthropic import Anthropic

st.set_page_config(
    page_title="AI Subtitle & Localisation Studio",
    page_icon="🎬",
    layout="wide"
)

# CHRISTMAS NIGHT DESIGN — CSS ONLY
st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg, #091827 0%, #102b45 55%, #163b58 100%
    );
    color: #f2f7fc;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* RED HEADINGS */
h1, h2, h3 {
    color: #E63946 !important;
    font-weight: 750 !important;
}

/* GENERAL TEXT */
.stApp p,
.stApp label,
.stApp [data-testid="stWidgetLabel"],
.stApp .stMarkdown {
    color: #e5f1fc;
}

/* ALERT BOXES */
[data-testid="stAlert"] {
    background: #1b3853;
    border-radius: 12px;
}

/* VIDEO UPLOAD */
[data-testid="stFileUploader"] {
    background: #1b3853;
    border: 1px dashed #83bce2;
    border-radius: 14px;
    padding: 14px;
}

/* BUTTONS */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(90deg, #3284b7, #72bde9);
    color: #071d30 !important;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 0.6rem 1rem;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #a4d9f7;
    color: #071d30 !important;
    border: none;
}

/* RESULT BOXES */
[data-testid="stExpander"] {
    background: #1b3853;
    border: 1px solid #456985;
    border-radius: 12px;
}

/* DROPDOWN */
[data-baseweb="select"] > div {
    background: #1b3853;
    border-color: #547a98;
}

/* FALLING SNOW */
.snowfall {
    position: fixed;
    top: -30px;
    left: 0;
    width: 100%;
    pointer-events: none;
    z-index: 999999;
    color: #c8eaff;
    opacity: 0.4;
    font-size: 18px;
    letter-spacing: 55px;
    white-space: nowrap;
    animation: snowfall 16s linear infinite;
}

@keyframes snowfall {
    from { transform: translateY(-40px); }
    to { transform: translateY(110vh); }
}

/* SANTA ANIMATION STAGE */
.santa-stage {
    position: relative;
    width: 100%;
    height: 260px;
    overflow: hidden;
    margin: 8px 0 20px 0;
    pointer-events: none;
}

/* SANTA AND REINDEER */
.santa-flight {
    position: absolute;
    top: 18px;
    left: -35%;
    white-space: nowrap;
    font-size: clamp(45px, 7vw, 82px);
    z-index: 5;
    animation: santaRide 14s linear infinite;
    filter: drop-shadow(0 8px 12px rgba(0,0,0,0.35));
}

@keyframes santaRide {
    0% {
        transform: translateX(0) scale(0.35);
        opacity: 0;
    }
    8% {
        opacity: 1;
    }
    45% {
        transform: translateX(55vw) scale(1.05);
        opacity: 1;
    }
    75% {
        transform: translateX(105vw) scale(1.35);
        opacity: 1;
    }
    90% {
        opacity: 0.5;
    }
    100% {
        transform: translateX(155vw) scale(1.55);
        opacity: 0;
    }
}

/* SUBTITLE GIFT LABELS */
.subtitle-gift {
    position: absolute;
    left: -30%;
    padding: 9px 16px;
    border-radius: 10px;
    background: linear-gradient(135deg, #b51f35, #e63946);
    color: white !important;
    font-size: clamp(12px, 1.5vw, 16px);
    font-weight: 750;
    white-space: nowrap;
    box-shadow: 0 5px 15px rgba(0,0,0,0.3);
    border: 1px solid #ffb7bd;
    z-index: 4;
    animation: giftJourney 14s linear infinite;
}

.gift-one {
    top: 115px;
    animation-delay: 0s;
}

.gift-two {
    top: 160px;
    animation-delay: 1.2s;
}

.gift-three {
    top: 205px;
    animation-delay: 2.4s;
}

.gift-four {
    top: 115px;
    animation-delay: 3.6s;
}

.gift-five {
    top: 160px;
    animation-delay: 4.8s;
}

.gift-six {
    top: 205px;
    animation-delay: 6s;
}

@keyframes giftJourney {
    0% {
        transform: translateX(0) scale(0.45);
        opacity: 0;
    }
    12% {
        opacity: 1;
    }
    55% {
        transform: translateX(65vw) scale(1.05);
        opacity: 1;
    }
    85% {
        transform: translateX(125vw) scale(1.15);
        opacity: 0.8;
    }
    100% {
        transform: translateX(155vw) scale(1.2);
        opacity: 0;
    }
}

/* MOBILE DISPLAY */
@media (max-width: 600px) {
    .santa-stage {
        height: 210px;
    }

    .santa-flight {
        font-size: 48px;
    }

    .subtitle-gift {
        padding: 6px 10px;
        font-size: 11px;
    }

    .gift-one, .gift-four {
        top: 95px;
    }

    .gift-two, .gift-five {
        top: 135px;
    }

    .gift-three, .gift-six {
        top: 175px;
    }
}

</style>
""", unsafe_allow_html=True)


# CHRISTMAS ANIMATION — HTML ONLY
st.markdown("""
<div class="snowfall">
❄　　 ❄　　 ❄　　 ❄　　 ❄　　 ❄　　 ❄
</div>

<div class="santa-stage">

    <div class="santa-flight">
        🦌 🦌 🛷🎅
    </div>

    <div class="subtitle-gift gift-one">
        🎁 Timed Subtitles
    </div>

    <div class="subtitle-gift gift-two">
        🎁 Hindi Translation
    </div>

    <div class="subtitle-gift gift-three">
        🎁 Marathi Translation
    </div>

    <div class="subtitle-gift gift-four">
        🎁 Uncertainty Detection
    </div>

    <div class="subtitle-gift gift-five">
        🎁 Reading-Speed Check
    </div>

    <div class="subtitle-gift gift-six">
        🎁 SRT Export
    </div>

</div>
""", unsafe_allow_html=True)


# WEBSITE HEADER
st.title("🎬 AI Subtitle & Localisation Studio")

st.markdown(
    "❄️ **Every story deserves to be understood.** "
    "Create timed subtitles and localise your videos."
)

st.info(
    "🎄 Upload a video, generate subtitles and review "
    "the translations before downloading."
)


# SECURE API KEYS
try:
    groq_key = st.secrets["GROQ_API_KEY"]
    claude_key = st.secrets["ANTHROPIC_API_KEY"]
except Exception:
    st.error("API keys are missing. Check Streamlit Secrets.")
    st.stop()


# VIDEO INPUT
st.subheader("🎥 Upload your video")

video = st.file_uploader(
    "Choose your video",
    type=["mp4", "mpeg", "mpga", "webm"]
)

source_language = st.selectbox(
    "🗣️ Spoken language",
    ["Auto detect", "English", "Hindi", "Marathi"]
)


# SRT GENERATOR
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
            return (
                f"{hours:02}:{minutes:02}:"
                f"{secs:02},{millis:03}"
            )

        output.append(
            f"{i}\n{stamp(start)} --> {stamp(end)}\n"
            f"{row[language]}\n"
        )

    return "\n".join(output)


# GENERATE SUBTITLES
if st.button("❄️ Generate subtitles", type="primary"):

    if not video:
        st.error("Please upload a video first.")
        st.stop()

    try:

        # STEP 1: AUDIO TRANSCRIPTION
        with st.spinner("Step 1/3: Listening to your video..."):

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


        # STEP 2: HINDI AND MARATHI TRANSLATION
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


        # STEP 3: READING SPEED VALIDATION
        with st.spinner("Step 3/3: Checking subtitle reading speed..."):

            for row in results:
                duration = max(
                    row["end"] - row["start"], 0.1
                )

                for lang in ["hi", "mr"]:
                    text = row[lang]
                    cps = len(text) / duration

                    row[f"{lang}_cps"] = round(cps, 1)
                    row[f"{lang}_speed_warning"] = cps > 17
                    row[f"{lang}_length_warning"] = len(text) > 42


        # DISPLAY RESULTS
        st.success("🎉 Subtitles generated successfully!")

        st.subheader("📝 Original transcript")
        st.write(transcript.text)

        st.subheader("🌍 Hindi and Marathi translations")

        for row in results:
            with st.expander(
                f"Subtitle {row['id']} — {row['start']:.1f}s"
            ):

                st.write("**Original:**", row["text"])
                st.write("**Hindi:**", row["hi"])
                st.write("**Marathi:**", row["mr"])

                if row["uncertain_hi"] or row["uncertain_mr"]:
                    st.warning(
                        "⚠️ Translation needs review: "
                        + row["reason"]
                    )

                if row["hi_speed_warning"] or row["mr_speed_warning"]:
                    st.warning(
                        "⚠️ Reading speed exceeds 17 characters per second."
                    )

                if row["hi_length_warning"] or row["mr_length_warning"]:
                    st.warning(
                        "⚠️ Subtitle line exceeds 42 characters."
                    )


        # DOWNLOAD SUBTITLE FILES
        st.subheader("⬇️ Download subtitle files")

        st.download_button(
            "🇮🇳 Download Hindi SRT",
            make_srt(results, "hi"),
            file_name="hindi_subtitles.srt",
            mime="text/plain"
        )

        st.download_button(
            "🇮🇳 Download Marathi SRT",
            make_srt(results, "mr"),
            file_name="marathi_subtitles.srt",
            mime="text/plain"
        )

        st.caption(
            "❄️ Made with AI Subtitle & Localisation Studio"
        )

    except Exception as e:
        st.error(f"Something went wrong: {e}")
        st.info(
            "Check the API connection, video and available credits."
        )
