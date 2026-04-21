import socket

# Настройки брокера
broker = "YOUR_VPS_IP"
port = 1883
client_id = "A76XX"

# Строим MQTT CONNECT пакет вручную
def build_mqtt_connect(client_id):
    client_id_bytes = client_id.encode()
    client_id_len = len(client_id_bytes)

    # Фиксированная часть CONNECT
    packet = bytearray()

    # 0x10 - Тип пакета CONNECT
    # оставим пока заглушку на оставшуюся длину (добавим потом)
    variable_header = bytearray([
        0x00, 0x04,              # Длина строки "MQTT"
        0x4D, 0x51, 0x54, 0x54,  # "MQTT"
        0x04,                    # Протокол уровень 4 (3.1.1)
        0x02,                    # Флаги: clean session
        0x00, 0x3C               # Keep Alive: 60 секунд
    ])

    payload = bytearray([
        0x00, client_id_len
    ]) + client_id_bytes

    remaining_length = len(variable_header) + len(payload)

    # Теперь собираем заголовок
    packet.append(0x10)  # CONNECT
    # Добавляем оставшуюся длину в формате MQTT (макс. 127)
    packet.append(remaining_length)

    # Добавляем переменную часть и payload
    packet += variable_header
    packet += payload

    return packet

# Создаём TCP-соединение
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((broker, port))

# Строим CONNECT пакет
connect_packet = build_mqtt_connect(client_id)

print("📤 Отправляем CONNECT:")
print(connect_packet.hex())

sock.send(connect_packet)

# Получаем ответ (CONNACK = 4 байта)
connack = sock.recv(4)
print("📥 Получен CONNACK:")
print(connack.hex())

# Расшифровка
if connack[0] == 0x20 and connack[1] == 0x02:
    if connack[3] == 0x00:
        print("✅ Успешное подключение к брокеру!")
    else:
        print(f"❌ Ошибка подключения: код {connack[3]}")
else:
    print("❌ Неверный формат ответа")

sock.close()
