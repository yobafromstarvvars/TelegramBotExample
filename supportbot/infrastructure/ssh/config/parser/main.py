from typing import Dict

from supportbot.infrastructure.ssh.config import SSHConfig

from adaptix import Retort



def load_config(ssh_config_dict: Dict, dcf: Retort) -> SSHConfig:
    return dcf.load(ssh_config_dict, SSHConfig)



