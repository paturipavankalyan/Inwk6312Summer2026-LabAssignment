from netmiko import Netmiko

device = {
    "device_type": "cisco_ios",
    "ip": "192.168.1.101",
    "username": "student",
    "password": "Meilab123",
    "port": "22",
}

# Loopback configuration commands
loopback_config = [
    "interface Loopback10",
    "description Created via Netmiko",
    "ip address 10.10.10.1 255.255.255.0"
]

net_connect = Netmiko(**device)

print(f"\nConfiguring {device['ip']}...")

output = net_connect.send_config_set(loopback_config)

print(output)

net_connect.disconnect()
