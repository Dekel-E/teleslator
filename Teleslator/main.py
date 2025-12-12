
# Replace 'API_ID' and 'API_HASH' with your actual values from my.telegram.org
from telethon import TelegramClient, events
from deep_translator import GoogleTranslator
from datetime import timedelta
import os

# Replace 'API_ID' and 'API_HASH' with your actual values from my.telegram.org
api_id = 'xxxx'
api_hash = 'xxxx'
phone_number = 'xxx'

translator = GoogleTranslator(source='auto', target='en')

client = TelegramClient('session_name', api_id, api_hash)

source_channel_links = [
    '@mayadeenchannel',
    '@Tasnimnews',
    '@almanarnews',
    '@almayadeen',
    '@mehwaralmokawma',
    '@C_Military1',
    '@Qudsn_hebrew',
    '@lebanonnews2',
    '@QudsN',
    '@alichoeib1970',
    '@bintjbeilnews',
    '@SerajSat',
    '@alakhbar_news',
    '@TyrePage',
    '@damascusv011',
    '@Homs_News'
]

destination_user_id =  'xxxx'  # Replace with the actual user ID or username


@client.on(events.NewMessage(chats=source_channel_links))
async def handler(event):
    original_text = event.message.message
    source_username = event.chat.username or "Unknown"
    source_title = event.chat.title or source_username
    timestamp = (event.message.date + timedelta(hours=2)).strftime('%Y-%m-%d %H:%M:%S')

    formatted_message = (
        f"*Source:* {source_title} (@{source_username})\n"
        f"*Time (UTC+3):* {timestamp}\n\n"
    )

    if original_text:
        translated_text = translator.translate(original_text)
        formatted_message += (

            f"*Translated Message:*\n{translated_text}"
        )

    if event.message.media:
        file_path = await event.message.download_media()
        await client.send_file(destination_user_id, file_path, caption=formatted_message)
        os.remove(file_path)
    else:

        await client.send_message(destination_user_id, formatted_message)


async def main():
    await client.start(phone=phone_number)
    print("Client is running...")

    await client.run_until_disconnected()


with client:
    client.loop.run_until_complete(main())