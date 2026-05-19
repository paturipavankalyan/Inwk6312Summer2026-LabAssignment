import yaml
import logging
from jinja2 import Environment, FileSystemLoader
from netmiko import Netmiko

logging.basicConfig(
    filename="net_config.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

hosts = yaml.safe_load(open("hosts.yml"))

env = Environment(loader=FileSystemLoader("."), trim_blocks=True)
template = env.get_template("config_template.j2")

for host in hosts["hosts"]:

    try:
        logging.info(f"Connecting to {host['ip']}")
        print(f"\nConnecting to {host['name']}")

        config = template.render(host=host)

        net_connect = Netmiko(
            host=host["ip"],
            username=host["username"],
            password=host["password"],
            port=host["port"],
            device_type=host["type"]
        )

        output = net_connect.send_config_set(config.split("\n"))

        logging.info(f"Config pushed to {host['ip']}")
        print("Config pushed successfully")

        net_connect.disconnect()

    except Exception as e:
        logging.error(f"Error on {host['ip']}: {e}")
        print(f"Error on {host['ip']}")
