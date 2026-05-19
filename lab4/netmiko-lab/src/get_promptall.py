from netmiko import Netmiko
from netmiko.exceptions import NetmikoTimeoutException
from netmiko.exceptions import NetmikoAuthenticationException

devices = [
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.101",
        "username": "student",
        "password": "Meilab123",
        "secret": "cisco",
        "port": "22",
    },
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.102",
        "username": "student",
        "password": "Meilab123",
        "secret": "cisco",
        "port": "22",
    },
    {
        "device_type": "cisco_ios",
        "ip": "192.168.1.103",
        "username": "student",
        "password": "Meilab123",
        "secret": "cisco",
        "port": "22",
    }
]

for device in devices:

    try:
        print(f"\nConnecting to {device['ip']} ...")

        net_connect = Netmiko(**device)

        print(f"Prompt: {net_connect.find_prompt()}")

        net_connect.disconnect()

    except NetmikoTimeoutException:
        print(f"Timeout connecting to {device['ip']}")

    except NetmikoAuthenticationException:
        print(f"Authentication failed for {device['ip']}")

    except Exception as error:
        print(f"Error: {error}")
