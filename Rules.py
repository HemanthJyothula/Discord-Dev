import requests
import json

# Replace with your webhook URL
WEBHOOK_URL = 'https://discord.com/api/webhooks/1276930143629213798/byjZM989S3K8DodYhgftaQLVmk48DAg1h2D6b5JVM7W2pyGQ2hVIGFOP-H209Y9-nj6A'

# JSON payload (your embedded message)
data = {
  "embeds": [
    {
      "title": "📜 Server Rules",
      "description": "Welcome to Tenacious Gaming! To keep our community safe and enjoyable for everyone, please follow these rules:",
      "color": 7506394,
      
      "fields": [
        {
          "name": "1. Be Respectful",
          "value": "Treat everyone with respect. No harassment, hate speech, or personal attacks will be tolerated."
        },
        {
          "name": "2. No Spamming",
          "value": "Avoid spamming messages, links, or emojis. Keep conversations relevant to the channel topic."
        },
        {
          "name": "3. Follow Discord TOS",
          "value": "Make sure you adhere to [Discord's Terms of Service](https://discord.com/terms) and [Community Guidelines](https://discord.com/guidelines)."
        },
        {
          "name": "5. Use Channels Correctly",
          "value": "Stick to the channel topics. For example, use #general-chat for casual conversation and #tech-talk for tech discussions."
        },
        {
          "name": "6. Moderation",
          "value": "Listen to the moderators and staff. If you have any issues or concerns, feel free to reach out to them."
        }
      ],
      "footer": {
        "text": "Thank you for being a part of Tenacious Gaming! Enjoy your stay!",
      }
    }
  ]
}

# Sending the POST request to Discord webhook URL
response = requests.post(WEBHOOK_URL, json=data)

# Checking for success
if response.status_code == 204:
    print("Message sent successfully!")
else:
    print(f"Failed to send message. Status code: {response.status_code}, Response: {response.text}")
