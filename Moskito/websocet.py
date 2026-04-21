import asyncio
import websockets

# Замените IP на IP-адрес вашего сервера
BROKER_WS_URI = "ws://YOUR_VPS_IP:8765"  # ← здесь IP сервера

async def listen_to_broker():
    try:
        async with websockets.connect(BROKER_WS_URI) as websocket:
            print(f"[INFO] Подключен к WebSocket: {BROKER_WS_URI}")
            async for message in websocket:
                print(f"[WS] Получено сообщение: {message}")
    except Exception as e:
        print(f"[ERROR] Ошибка подключения к WebSocket: {e}")

if __name__ == "__main__":
    asyncio.run(listen_to_broker())
