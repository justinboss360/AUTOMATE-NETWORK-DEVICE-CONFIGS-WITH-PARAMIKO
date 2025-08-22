import paramiko
import time

# Define commands to run on the devices
commands = [
    "show ip interface brief\n\n",
    "show interface description\n\n",
    "show cdp neighbor\n"
]

# List of devices (IP addresses) to connect to
devices = ["10.153.6.15","10.153.6.19","10.153.6.189"]
#["172.27.135.250","172.27.135.249","172.27.135.247","172.27.195.193"]

# Maximum buffer size for receiving output
buffer_max_size = 50000

# Initialize SSH client
ssh = paramiko.SSHClient()

# Function to clear the buffer and return the output
def clear_buffer(connection):
    output = b""
    while connection.recv_ready():
        output += connection.recv(buffer_max_size)
    return output

# Open file to write the output
with open("AGGSW8.txt", "w") as file:
    # Iterate over each device
    for ip in devices:
        try:
            # Set missing host key policy and connect to the device
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(hostname=ip, username="justin.egbunonwo", password="Queen0fMyLife@2025")
            new_connection = ssh.invoke_shell()  # Open interactive session

            time.sleep(8)  # Wait for session to establish

            # Send command to set terminal length to 0 to disable pagination
            new_connection.send("terminal length 0 \n")
            output = clear_buffer(new_connection)

            # Run each command on the device
            for command in commands:
                new_connection.send(command)
                time.sleep(5)  # Give time for the command to execute

                # Receive and decode the output
                output = new_connection.recv(buffer_max_size)
                decoded_output = output.decode('utf-8')

                # Print output for debugging
                print(decoded_output)

                # Write output to the file
                file.write(f"Output from device {ip} for command {command}:\n")
                file.write(decoded_output + "\n\n")

        except Exception as e:
            print(f"Error connecting to {ip}: {e}")

        finally:
            # Close the SSH connection after use
            ssh.close()


