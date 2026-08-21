import paramiko
import time

ssh_client = paramiko.SSHClient()
ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

linux = {'hostname': '192.168.1.123', 'port': '22', 'username':'llusty1', 'password': 'llusty1'}
print(f'Connecting to {linux["hostname"]}')
ssh_client.connect(**linux, look_for_keys=False, allow_agent=False)

# each Linux command runs in its own shell and has its own input, output and error
stdin, stdout, stderr = ssh_client.exec_command('ip addr\n')
output = stdout.read()
output = output.decode()
print(output)

# stdin, stdout, stderr = ssh_client.exec_command('cat /etc/shadow\n')
# time.sleep(0.5)
# output = stdout.read()
# output = output.decode()
# print(output)

# reading from standard error
print(stderr.read().decode())

if ssh_client.get_transport().is_active() == True:
    print('Closing connection')
    ssh_client.close()