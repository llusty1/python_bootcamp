import paramiko
import time
import getpass
ssh_client = paramiko.SSHClient()
ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

password = getpass.getpass("Enter password:")
router = {"hostname": "192.168.1.88", "port": 22, "username": "admin", "password": "password"}
print("Connecting to 192.168.1.88")
ssh_client.connect(**router, look_for_keys=False, allow_agent=False)

shell = ssh_client.invoke_shell()
shell.send('terminal length 0\n')
shell.send('show version\n')
shell.send('show ip int brief\n')
time.sleep(1)

output = shell.recv(1000)
output = output.decode("utf-8")
print(output)


if ssh_client.get_transport().is_active() == True:
    print("Closing connection")
    ssh_client.close()