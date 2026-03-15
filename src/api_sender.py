import aiohttp
import asyncio
from src.logger import log_info, log_error

API_URL = "https://jsonplaceholder.typicode.com/posts"


async def send_one(session, payload):

    try:
        async with session.post(API_URL, json=payload) as response:

            if response.status == 201:
                log_info(f"Sent successfully: {payload}")
            else:
                log_error(f"Failed sending: {payload}")

    except Exception as e:
        log_error(str(e))


async def send_all(data_list):

    async with aiohttp.ClientSession() as session:

        tasks = []

        for data in data_list:
            tasks.append(send_one(session, data))

        await asyncio.gather(*tasks)