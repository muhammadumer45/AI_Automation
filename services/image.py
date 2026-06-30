import urllib.parse
import random


POLLINATIONS_IMAGE_API = "https://image.pollinations.ai/prompt"


def _build_image_prompt(topic):
    clean_topic = " ".join(str(topic or "").split())
    if not clean_topic:
        clean_topic = "professional LinkedIn growth"

    return (
        "Create a professional LinkedIn post visual about "
        f"{clean_topic}. "
        "Modern business style, clean composition, realistic high-quality "
        "illustration, strong focal point, social media friendly, no text, "
        "no watermark, no logo."
    )


def generate_image(topic):
    prompt = _build_image_prompt(topic)
    encoded_prompt = urllib.parse.quote(prompt)
    seed = random.randint(1, 999999)

    params = urllib.parse.urlencode({
        "width": 1024,
        "height": 1024,
        "seed": seed,
        "model": "flux",
        "nologo": "true",
    })

    return f"{POLLINATIONS_IMAGE_API}/{encoded_prompt}?{params}"
