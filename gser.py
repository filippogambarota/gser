import click
import os
import yaml
import subprocess

class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def tick():
    return '\u2713'

def text_green(msg):
    out = bcolors.OKGREEN + msg + bcolors.ENDC
    return out

def text_blue(msg):
    out = bcolors.OKBLUE + msg + bcolors.ENDC
    return out

def success(msg):
    print(text_green(tick()) + " " +  msg)

def mkdir(x):
	if not os.path.isdir(x):
		os.mkdir(x)

def init_config_file():
    config = {
    	"remote": "remote server"
    }
    with open('.gser', 'w') as outfile:
        yaml.dump(config, outfile, default_flow_style=False, sort_keys=False)

def read_config_file():
    with open('.gser', 'r') as f:
        config_file = yaml.load(f, Loader=yaml.FullLoader) # also, yaml.SafeLoader
    return config_file

def init():
	if os.path.isfile(".gser"):
		raise click.ClickException("already a gser folder, delete the .gser folder to re-init!")
	else:
		init_config_file()

def push():
	config = read_config_file()
	push_cmd = "rsync -a --exclude '.git' '$PWD' '{}'".format(config["remote"])
	#subprocess.run(push_cmd, shell=True, check=True)
	print(push_cmd)

def pull():
	config = read_config_file()
	pull_cmd = "rsync -a --exclude '.git' '{}' .".format(config["remote"])
	#subprocess.run(pull_cmd, shell=True, check=True)
	print(pull_cmd)

def is_gser():
	if not os.path.isfile(".gser"):
		raise click.ClickException("not a gser folder. run gser init")

@click.command()
@click.argument('cmd')
def gser(cmd):
    if cmd == "init":
        init()
        success("gser folder initialized!")
    elif cmd == "push":
    	is_gser()
    	push()
    elif cmd == "pull":
    	is_gser()
    	pull()
    else:
    	raise click.ClickException("command {} not implemented!".format(cmd))

if __name__ == "__main__":
    gser()
