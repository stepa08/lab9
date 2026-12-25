ips = [
    "172.16.5.10", "8.8.4.4", "172.16.5.10",
    "192.168.0.1", "1.1.1.1", "8.8.4.4", "10.10.10.10"
]

# Убираем дубликаты
unique_ips = set(ips)

# Сортируем по октетам
sorted_ips = sorted(unique_ips, key=lambda ip: tuple(map(int, ip.split('.'))))

print("Уникальные IP:")
for ip in sorted_ips:
    print(ip)