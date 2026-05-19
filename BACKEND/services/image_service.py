import requests
import os
import urllib.parse

def generate_image(prompt):

    # FIX: safer folder creation
    folder = "outputs/images"
    if not os.path.exists(folder):
        os.makedirs(folder)

    encoded_prompt = urllib.parse.quote(prompt)

    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"

    response = requests.get(url)

    file_path = os.path.join(folder, "generated_image.jpg")

    if response.status_code == 200:
        with open(file_path, "wb") as f:
            f.write(response.content)
        return "/outputs/images/generated_image.jpg"
    else:
        return None