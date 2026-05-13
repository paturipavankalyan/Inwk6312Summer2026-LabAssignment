from jinja2 import Environment, FileSystemLoader
import yaml

ENV = Environment(loader=FileSystemLoader('.'))

template = ENV.get_template("router-template.j2")

with open("router.yml") as f:
    data = yaml.safe_load(f)

for router in data["routers"]:

    output = template.render(router=router)

    print(output)
    print("=" * 40)
