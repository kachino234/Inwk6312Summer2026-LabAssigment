from netmiko import Netmiko

devices = [
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "port": 22
    },
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.102",
        "username": "student",
        "password": "Meilab123",
        "port": 22
    },
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.103",
        "username": "student",
        "password": "Meilab123",
        "port": 22
    },
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.104",
        "username": "student",
        "password": "Meilab123",
        "port": 22
    }

]

for device in devices:
    net_connect = Netmiko(**device)
    
    output = net_connect.send_command("sh ip int br", use_textfsm=True)
    output2 = net_connect.send_command("sh ip route", use_textfsm=True)
    net_connect.disconnect()
    print(device['ip'])
    for interface in output:
       print(interface['interface'])
    for route in output2:
       print(route['protocol'], route['network'], route['distance'], route['metric'])

    print("-"*100)
