import yaml
from netmiko import Netmiko

hosts = yaml.safe_load(open("hosts.yml"))

for host in hosts["hosts"]:

    print(f"\n===== {host['name']} =====")

    net_connect = Netmiko(
        host=host["ip"],
        username=host["username"],
        password=host["password"],
        port=host["port"],
        device_type=host["type"]
    )

    output = net_connect.send_command("show ip route", use_textfsm=True)

    net_connect.disconnect()

    for route in output:

        print(
            f"{route['protocol']} | "
            f"{route['network']} | "
            f"{route['distance']} | "
            f"{route['metric']}"
        )
