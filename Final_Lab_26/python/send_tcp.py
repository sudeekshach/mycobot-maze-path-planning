import socket
import csv
import time

def angles_match(current_angles, target_angles, tolerance=0.02):
    """
    Checks if the current angles match the target angles within a given tolerance.

    :param current_angles: List of angles returned by the robot.
    :param target_angles: List of angles sent to the robot.
    :param tolerance: Acceptable difference for each angle.
    :return: True if all angles match within tolerance, False otherwise.
    """
    return all(abs(ca - ta) <= tolerance for ca, ta in zip(current_angles, target_angles))


def send_tcp_packets_reusing_socket(server_ip, server_port, csv_file, move_speed=500, retries=3):
    """
    Reads joint angles from a CSV file and sends commands to the robot using a single socket connection.

    :param server_ip: IP address of the robot server.
    :param server_port: Port of the robot server.
    :param csv_file: Path to the CSV file with joint angles.
    :param move_speed: Speed of the robot's movement
    """

    try:
        # Create a TCP socket and connect once
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        print(f"Connecting to {server_ip}:{server_port}")
        client_socket.connect((server_ip, server_port))
        print(f"Connected to {server_ip}:{server_port}")

        with open(csv_file, mode='r') as file:
            csv_reader = csv.reader(file)
            for i, row in enumerate(csv_reader):
                # Convert the row to float joint angles
                try:
                    joint_angles = [float(angle) for angle in row]
                except ValueError as e:
                    print(f"Error parsing row {i + 1}: {row}. Skipping. ({e})")
                    continue

                if len(joint_angles) != 6:
                    print(f"Row {i + 1} does not have 6 joint angles. Skipping.")
                    continue

                # Construct the command string
                command = f"set_angles({', '.join(map(str, joint_angles))}, {move_speed})"

                for _ in range(retries):
                    try:
                        # Send the command
                        print(f"Sending command for row {i + 1}: {command}")
                        client_socket.sendall(command.encode('utf-8'))

                        # Receive a response
                        response = client_socket.recv(1024).decode('utf-8')
                        # Check if the command was acknowledged

                        if response == "set_angles:[ok]":
                            print(f"Received: {response}")
                            break
                        print(f"Received: {response}")
                    except socket.error as e:
                        print(f"Socket error: {e}")
                        break

                if response != "set_angles:[ok]":
                    continue

                for _ in range(retries*10):
                    command = "get_angles()"
                    time.sleep(0.1)
                    try:
                        client_socket.sendall(command.encode('utf-8'))
                        response = client_socket.recv(1024).decode('utf-8')
                    except socket.error as e:
                        print(f"Socket error: {e}")
                    if response:
                        received_angles = list(map(float, response.replace("get_angles:", "").strip('[]').split(',')))
                        if angles_match([round(a, 2) for a in joint_angles], received_angles):
                            print(f"Angles match: {received_angles}")
                            break
                

                # Wait before sending the next command
                time.sleep(0.2)

    except FileNotFoundError:
        print(f"Error: File '{csv_file}' not found.")
    except socket.error as e:
        print(f"Socket error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")
    finally:
        # Close the socket when done
        if 'client_socket' in locals():
            client_socket.close()
            print("Connection closed.")

if __name__ == "__main__":
    SERVER_IP = "192.168.1.159"
    SERVER_PORT = 5001
    CSV_FILE = "angles.csv"  # Path to the CSV file

    MOVE_SPEED = 500

    # Wait for MATLAB Simulation
    print("Waiting for simulation to run.")
    time.sleep(2)
    print("Executing...")
    # Send robot commands from the CSV file
    send_tcp_packets_reusing_socket(SERVER_IP, SERVER_PORT, CSV_FILE, MOVE_SPEED)
