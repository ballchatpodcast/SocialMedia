import requests

ACCESS_TOKEN = 'YOUR_ACCESS_TOKEN'
INSTAGRAM_USER_ID = 'YOUR_INSTAGRAM_USER_ID'
IMAGE_URL = 'https://example.com/image.jpg'
CAPTION = 'Your caption here'

# Step 1: Create media object
media_url = f'https://graph.facebook.com/v19.0/{INSTAGRAM_USER_ID}/media'
media_payload = {
    'image_url': IMAGE_URL,
    'caption': CAPTION,
    'access_token': ACCESS_TOKEN
}
media_response = requests.post(media_url, data=media_payload)
media_id = media_response.json().get('id')

# Step 2: Publish media
if media_id:
    publish_url = f'https://graph.facebook.com/v19.0/{INSTAGRAM_USER_ID}/media_publish'
    publish_payload = {
        'creation_id': media_id,
        'access_token': ACCESS_TOKEN
    }
    publish_response = requests.post(publish_url, data=publish_payload)
    print(publish_response.json())
else:
    print('Failed to create media object:', media_response.text)