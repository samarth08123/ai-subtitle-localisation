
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

# ==========================================
# CHRISTMAS NIGHT DESIGN
# ==========================================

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

h1, h2, h3 {
    color: #E63946 !important;
    font-weight: 750 !important;
}

.stApp p,
.stApp label,
.stApp [data-testid="stWidgetLabel"],
.stApp .stMarkdown {
    color: #e5f1fc;
}

[data-testid="stAlert"] {
    background: #1b3853;
    border-radius: 12px;
}

[data-testid="stFileUploader"] {
    background: #1b3853;
    border: 1px dashed #83bce2;
    border-radius: 14px;
    padding: 14px;
}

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

[data-testid="stExpander"] {
    background: #1b3853;
    border: 1px solid #456985;
    border-radius: 12px;
}

[data-baseweb="select"] > div {
    background: #1b3853;
    border-color: #547a98;
}

/* SNOW */
.snowfall {
    position: fixed;
    top: 0;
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
    to { transform: translateY(100vh); }
}

/* SANTA ANIMATION */
.santa-stage {
    position: relative;
    width: 100%;
    height: 220px;
    overflow: hidden;
    perspective: 900px;
    margin: 5px auto 12px auto;
    pointer-events: none;
}

.santa-flight {
    position: absolute;
    left: 50%;
    top: 48%;
    white-space: nowrap;
    font-size: 35px;
    opacity: 0;
    transform: translate(-50%, -50%) scale(0.08);
    animation: santaApproach 6s ease-in-out forwards;
    filter: drop-shadow(0 0 12px rgba(160, 220, 255, 0.5));
}

@keyframes santaApproach {
    0% {
        opacity: 0;
        transform: translate(-50%, -50%) scale(0.08);
    }
    12% {
        opacity: 1;
        transform: translate(-50%, -50%) scale(0.16);
    }
    48% {
        opacity: 1;
        transform: translate(-50%, -50%) scale(0.65);
    }
    72% {
        opacity: 1;
        transform: translate(-50%, -50%) scale(1.15);
    }
    88% {
        opacity: 1;
        transform: translate(-50%, -50%) scale(1.5);
    }
    100% {
        opacity: 0;
        transform: translate(-50%, -50%) scale(1.9);
    }
}

/* FLYING SUBTITLE GIFTS */
.subtitle-gift {
    position: absolute;
    left: 50%;
    top: 48%;
    z-index: 2;
    padding: 7px 10px;
    min-width: 105px;
    text-align: center;
    border: 1px solid #f6d889;
    border-radius: 8px;
    background: linear-gradient(135deg, #b52336, #761629);
    color: #fff !important;
    box-shadow: 0 5px 18px rgba(0,0,0,0.35);
    font-size: 10px;
    font-weight: 800;
    line-height: 1.3;
    opacity: 0;
    transform: translate(-50%, -50%) scale(0.1);
    animation: giftFly 3.4s ease-out forwards;
    animation-delay: 2.7s;
}

.subtitle-gift::before {
    content: "🎁";
    display: block;
    font-size: 24px;
    margin-bottom: 3px;
}

.gift-one {
    --gift-x: -260px;
    --gift-y: -55px;
}

.gift-two {
    --gift-x: -155px;
    --gift-y: 65px;
    animation-delay: 3s;
}

.gift-three {
    --gift-x: 0px;
    --gift-y: -80px;
    animation-delay: 3.2s;
}

.gift-four {
    --gift-x: 155px;
    --gift-y: 65px;
    animation-delay: 3.4s;
}

.gift-five {
    --gift-x: 260px;
    --gift-y: -55px;
    animation-delay: 3.6s;
}

.gift-six {
    --gift-x: 0px;
    --gift-y: 95px;
    animation-delay: 3.8s;
}

@keyframes giftFly {
    0% {
        opacity: 0;
        transform: translate(-50%, -50%) scale(0.1);
    }
    20% {
        opacity: 1;
        transform: translate(-50%, -50%) scale(0.65);
    }
    75% {
        opacity: 1;
        transform: translate(
            calc(-50% + var(--gift-x)),
            calc(-50% + var(--gift-y))
        ) scale(1);
    }
    100% {
        opacity: 0;
        transform: translate(
            calc(-50% + var(--gift-x)),
            calc(-50% + var(--gift-y))
        ) scale(1.05);
    }
}

/* MOBILE */
@media (max-width: 600px) {
    .santa-stage {
        height: 190px;
    }

    .santa-flight {
        font-size: 25px;
    }

    .subtitle-gift {
        min-width: 78px;
        font-size: 8px;
        padding: 5px;
    }

    .gift-one { --gift-x: -115px; }
    .gift-two { --gift-x: -75px; }
    .gift-three { --gift-y: -65px; }
    .gift-four { --gift-x: 75px; }
    .gift-five { --gift-x: 115px; }
    .gift-six { --gift-y: 75px; }
}

/* REDUCE MOTION ACCESSIBILITY */
@media (prefers-reduced-motion: reduce) {
    .santa-flight,
    .subtitle-gift,
    .snowfall {
        animation: none !important;
        opacity: 0 !important;
    }
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# SANTA ANIMATION - SEPARATE HTML BLOCK
# ==========================================

st.markdown("""
<div class="snowfall">❄　 ❄　 ❄　 ❄　 ❄　 ❄</div>

<div class="santa-stage">

    <div class="santa-flight">
        🦌 🦌 🛷🎅
    </div>

    <div class="subtitle-gift gift-one">
        Timed Subtitles
    </div>

    <div class="subtitle-gift gift-two">
        Hindi Translation
    </div>

    <div class="subtitle-gift gift-three">
        Marathi Translation
    </div>

    <div class="subtitle-gift gift-four">
        Uncertainty Detection
    </div>

    <div class="subtitle-gift gift-five">
        Reading-Speed Check
    </div>

    <div class="subtitle-gift gift-six">
        SRT Export
    </div>

</div>
""", unsafe_allow_html=True)


# ==========================================
# WEBSITE HEADER
# ==========================================

st.title("🎬 AI Subtitle & Localisation Studio")

st.markdown(
    "❄️ **Every story deserves to be understood.** "
    "Create timed subtitles and localise your videos."
)

st.info(
    "🎄 Upload a video, generate subtitles and review "
    "the translations before downloading."
)


# ==========================================
# API KEYS
# ==========================================

try:
    groq_key = st.secrets["GROQ_API_KEY"]
    claude_key = st.secrets["ANTHROPIC_API_KEY"]
except Exception:
    st.error("API keys are missing. Check Streamlit Secrets.")
    st.stop()


# ==========================================
# VIDEO INPUT
# ==========================================

st.subheader("🎥 Upload your video")

video = st.file_uploader(
    "Choose your video",
    type=["mp4", "mpeg", "mpga", "webm"]
)

source_language = st.selectbox(
    "🗣️ Spoken language",
    ["Auto detect", "English", "Hindi", "Marathi"]
)


# ==========================================
# SRT GENERATOR
# ==========================================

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


# ==========================================
# GENERATE SUBTITLES
# ==========================================

if st.button("❄️ Generate subtitles", type="primary"):

    if not video:
        st.error("Please upload a video first.")
        st.stop()

    try:

        # STEP 1: TRANSCRIPTION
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


        # STEP 2: TRANSLATION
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
                    subtitle_text = row[lang]
                    cps = len(subtitle_text) / duration

                    row[f"{lang}_cps"] = round(cps, 1)
                    row[f"{lang}_speed_warning"] = cps > 17
                    row[f"{lang}_length_warning"] = len(subtitle_text) > 42


        # ==========================================
        # DISPLAY RESULTS
        # ==========================================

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


        # ==========================================
        # DOWNLOAD SUBTITLE FILES
        # ==========================================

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
