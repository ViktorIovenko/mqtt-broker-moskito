import asyncio
import websockets

UPSTREAM_URI = "ws://YOUR_VPS_IP:8765"

async def listen_only():
    try:
        async with websockets.connect(UPSTREAM_URI) as ws:
            print(f"[+] Подключено к {UPSTREAM_URI}")
            async for message in ws:
                print(f"[BROKER]: {message}")
    except Exception as e:
        print(f"[!] Ошибка: {e}")

if __name__ == "__main__":
    asyncio.run(listen_only())
