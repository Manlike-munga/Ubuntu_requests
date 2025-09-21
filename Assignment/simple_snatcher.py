import os
import requests
import uuid

# Ask the user for an image URL
url = input("Please enter the image URL: ")

# Create the directory if it doesn't exist
folder_name = "Fetched_Images"
os.makedirs(folder_name, exist_ok=True)

try:
    # Try to download the image
    response = requests.get(url)
    response.raise_for_status()  # Raise error if the download failed

    # Extract filename or generate one
    filename = url.split("/")[-1]
    if not filename or "." not in filename:
        filename = f"image_{uuid.uuid4().hex}.jpg"  # fallback name

    filepath = os.path.join(folder_name, filename)

    # Save the image in binary mode
    with open(filepath, "wb") as f:
        f.write(response.content)

    print("Image saved successfully as", filename)

except requests.exceptions.RequestException as e:
    print("Oops! Something went wrong while downloading the image.")
    print("Error:", e)