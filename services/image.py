import requests
import urllib.parse

def generate_image(topic):
    encoded = urllib.parse.quote(topic)
    return f"https://image.pollinations.ai/prompt/{encoded}"