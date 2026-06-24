import requests

ACCESS_TOKEN = "AQUgEfRtP7sEHaa1VLIs060Sa52p3tIVu5IFdAy4NdrEtgIPYo_YBmma3D2Bg0dwCFlZSOZYAoVWPP5aUyjpaU3Hrjv2krVNGKnaST4pTsFb3EFoA9cLetJLi7gN_r73Hgv840QAJ4Nlj2SNV2oBCEexHb2SvxfpKmfFP28mRwSoHCDDOWUCYX-Hq5MTT4RNlj466y21ddrltIy71qtwJLa5YyI1AwtVjwq9Pwiyh5yHq4vsKYBLHEnwq_6OuZvCFWM49JBJiEL-QrFpVOK80XLjRhh0RXBzrrSxOLYL7q3sJ6ZNHdryD7b9lJmDK0XwXsC5BEeHsDZn5u9cpHBBfoYMXhvH4g"

def post_to_linkedin(text):

    url = "https://api.linkedin.com/v2/ugcPosts"

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "X-Restli-Protocol-Version": "2.0.0",
        "Content-Type": "application/json"
    }

    payload = {
        "author": "urn:li:person:saiKCBWakK",
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {
                    "text": text
                },
                "shareMediaCategory": "NONE"
            }
        },
        "visibility": {
            "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
        }
    }

    requests.post(url, json=payload, headers=headers)