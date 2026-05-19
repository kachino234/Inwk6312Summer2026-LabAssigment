from netmiko import Netmiko

devices = [
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "port": 22
    }
]

description = "Description set with Netmiko"
loopback_ip = "150.1.1.1 255.255.255.255"

description_config = [
    "interface GigabitEthernet3",
    f"description {description}"
]
loopback_config = [
    "interface loopback 0",
    f"ip address {loopback_ip}"
]


for device in devices:
    net_connect = Netmiko(**device)
    output = net_connect.send_config_set(description_config)
    output2 = net_connect.send_config_set(loopback_config)
    print(output, output2)
    net_connect.disconnect()
