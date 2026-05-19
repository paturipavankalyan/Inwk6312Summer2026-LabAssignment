import yaml
from jinja2 import Environment, FileSystemLoader
from netmiko import Netmiko

hosts = yaml.safe_load(open("hosts.yml"))

env = Environment(loader=FileSystemLoader("."), trim_blocks=True)
template = env.get_template("config_template.j2")

for host in hosts["hosts"]:

    print(f"\nConfiguring {host['name']} ({host['ip']})")

    config = template.render(host=host)

    net_connect = Netmiko(
        host=host["ip"],
        username=host["username"],
        password=host["password"],
        port=host["port"],
        device_type=host["type"]
    )

    output = net_connect.send_config_set(config.split("\n"))

    print(output)

    net_connect.disconnect()
