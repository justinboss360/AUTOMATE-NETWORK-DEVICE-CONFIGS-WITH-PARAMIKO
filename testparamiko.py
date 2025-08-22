import paramiko
import time

buffer_max_size = 65535

def clear_buffer (ssh):
    if ssh.recv_ready():
        return ssh.recv(buffer_max_size)
    


ssh = paramiko.SSHClient()
commands = ["show run\n", "show ip interface brief\n", "show interface description\n", "show cdp neighbor\n", "show ip eigrp neigh"]


ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
ssh.connect (hostname="192.168.107.1", username="dnacuser", password="d1BjM1FG")
new_connection = ssh.invoke_shell() # an interactive session and a new channel is opened here 
time.sleep(8)
new_connection.send("terminal length 0 \n")
output = clear_buffer(new_connection)

with open("abbatorcash.txt", "w") as file:
    for command in commands:
        new_connection.send(command)
        time.sleep(5)
        output = new_connection.recv(buffer_max_size)
        decoded_output = output.decode('utf-8')
        print(decoded_output)
        file.write(decoded_output)

new_connection.close()



# on with an SSH server. This class wraps Transport, Channel, and SFTPClient to take care of most aspects of authenticating and opening channels. A typical use case is:

# client = SSHClient()
# client.load_system_host_keys()
# client.connect('ssh.example.com')
# stdin, stdout, stderr = client.exec_command('ls -l')
# You may pass in explicit overrides for authentication and server host key checking. The default mechanism is to try to use local key files or an SSH agent (if one is running).



