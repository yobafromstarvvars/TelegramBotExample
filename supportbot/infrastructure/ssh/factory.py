from supportbot.infrastructure.ssh.config.models.main import SSHConnectionConfig
import asyncssh




async def create_sshtunnel(ssh_config: SSHConnectionConfig) -> asyncssh.SSHClientConnection:
    return await asyncssh.connect(
        host=ssh_config.host,
        port=ssh_config.port,
        username=ssh_config.username,
        password=ssh_config.password,
        known_hosts=ssh_config.known_hosts
    )


