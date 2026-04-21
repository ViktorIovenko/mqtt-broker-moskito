import socket
import time

# Параметры сервера (измените IP, если нужно)
HOST = 'YOUR_VPS_IP'   # IP вашего VPS
PORT = 5000       # Тот же порт, что и у сервера

# ================= НАСТРОЙКИ УСТРОЙСТВА =================
device_num = '00001'  # Добавлено: фиксированный номер устройства
msg_num = 1           # Начинаем счётчик с 1
# ========================================================

while True:
    # ============ ФОРМИРУЕМ ТЕКСТ СООБЩЕНИЯ ============
    msg_text = f"Hello from device {device_num}"  # Тестовый текст
    full_msg = f"{device_num}\\{msg_num}\\{msg_text}"
    # ====================================================

    # ======== ОТКРЫВАЕМ СОКЕТ, ОТПРАВЛЯЕМ, ПРИНИМАЕМ =======
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect((HOST, PORT))
        sock.sendall(full_msg.encode('utf-8'))
        response = sock.recv(1024).decode('utf-8')
    # =======================================================

    print(f"Отправлено: {full_msg}")
    print(f"Ответ сервера: {response}")

    msg_num += 1  # Увеличиваем номер сообщения
    time.sleep(1) # Добавлено: задержка в 1 секунду перед следующим сообщением
