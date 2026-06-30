import requests

from config import LINKEDIN_ACCESS_TOKEN, LINKEDIN_AUTHOR_URN


UGC_POSTS_URL = "https://api.linkedin.com/v2/ugcPosts"
REGISTER_UPLOAD_URL = "https://api.linkedin.com/v2/assets?action=registerUpload"


def _linkedin_headers(content_type="application/json"):
    if not LINKEDIN_ACCESS_TOKEN:
        raise RuntimeError("LINKEDIN_ACCESS_TOKEN is missing in .env")

    headers = {
        "Authorization": f"Bearer {LINKEDIN_ACCESS_TOKEN}",
        "X-Restli-Protocol-Version": "2.0.0",
    }
    if content_type:
        headers["Content-Type"] = content_type
    return headers


def _author_urn():
    if not LINKEDIN_AUTHOR_URN:
        raise RuntimeError("LINKEDIN_AUTHOR_URN is missing in .env")
    return LINKEDIN_AUTHOR_URN


def _raise_for_linkedin(response, action):
    if response.ok:
        return
    raise RuntimeError(
        f"LinkedIn {action} failed: {response.status_code} {response.text}"
    )


def _download_image(image_url):
    response = requests.get(image_url, timeout=45)
    response.raise_for_status()

    content_type = response.headers.get("content-type", "")
    if not content_type.startswith("image/"):
        raise RuntimeError(f"Image URL did not return an image: {content_type}")

    return response.content


def _register_image_upload():
    payload = {
        "registerUploadRequest": {
            "recipes": ["urn:li:digitalmediaRecipe:feedshare-image"],
            "owner": _author_urn(),
            "serviceRelationships": [
                {
                    "relationshipType": "OWNER",
                    "identifier": "urn:li:userGeneratedContent",
                }
            ],
        }
    }

    response = requests.post(
        REGISTER_UPLOAD_URL,
        json=payload,
        headers=_linkedin_headers(),
        timeout=30,
    )
    _raise_for_linkedin(response, "image upload registration")

    value = response.json()["value"]
    upload_url = value["uploadMechanism"][
        "com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest"
    ]["uploadUrl"]

    return value["asset"], upload_url


def _upload_image_binary(upload_url, image_bytes):
    response = requests.put(
        upload_url,
        data=image_bytes,
        headers=_linkedin_headers(content_type=None),
        timeout=60,
    )
    _raise_for_linkedin(response, "image binary upload")


def post_to_linkedin(text, image_url=None):
    media_category = "NONE"
    media = None

    if image_url:
        image_bytes = _download_image(image_url)
        asset_urn, upload_url = _register_image_upload()
        _upload_image_binary(upload_url, image_bytes)

        media_category = "IMAGE"
        media = [
            {
                "status": "READY",
                "description": {"text": "AI generated LinkedIn post image"},
                "media": asset_urn,
                "title": {"text": "AI Generated Image"},
            }
        ]

    share_content = {
        "shareCommentary": {"text": text},
        "shareMediaCategory": media_category,
    }
    if media:
        share_content["media"] = media

    payload = {
        "author": _author_urn(),
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": share_content
        },
        "visibility": {
            "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
        },
    }

    response = requests.post(
        UGC_POSTS_URL,
        json=payload,
        headers=_linkedin_headers(),
        timeout=30,
    )
    _raise_for_linkedin(response, "post creation")

    return response.headers.get("X-RestLi-Id")
