import click
import os
import yaml
import subprocess


def symbols(sy):
    match sy:
        case "tick":
            return '\u2705'
        case "x":
            return '\u274C'

def logger(msg, type):
    if type == "success":
        msg = symbols("tick") + " " + msg
    elif type == "error":
        msg = symbols("x") + " " + msg
    print(msg)

def read_config_file():
    with open('.gser', 'r') as f:
        config_file = yaml.safe_load(f, Loader=yaml.FullLoader) # also, yaml.SafeLoader
    return config_file

def write_config_file(x):
    with open('.gser', 'w') as outfile:
        yaml.dump(x, outfile, default_flow_style=False, sort_keys=False)

def is_gser():
	if not os.path.isfile(".gser"):
		raise click.ClickException("not a gser folder. run gser init")

@click.group()
def gser():
    """gser - simple rsync-based sync tool"""
    pass

@gser.command()
def init():
    if os.path.isfile(".gser"):
        #raise click.ClickException("already a gser folder, delete the .gser folder to re-init!")
        logger("already a gser folder, delete the .gser folder to re-init!", "error")
    else:
        config = {
            "remote": "remote server"
        }
        write_config_file(config)
        logger("gser initialized!", "success")

@gser.command()
def push():
    is_gser()
    config = read_config_file()

@gser.command()
def pull():
    is_gser()
    config = read_config_file()
    """
    subprocess.run([
        "rsync",
        "-a",
        "--exclude", ".git",
        config["remote"],  # remote source
        os.getcwd() + "/"  # local destination
    ], check=True)
    """

@gser.command()
@click.argument("key")
@click.argument("value")
def set(key, value):
    is_gser()
    config = read_config_file()
    if key in config:
        config[key] = value
        write_config_file(config)
    else:
        raise click.ClickException("unknown key {}".format(key))

if __name__ == "__main__":
    gser()
