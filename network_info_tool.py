import socket , uuid , urllib.request , subprocess , platform

def show_menu():
    print("\n=== Network Info Tool ===")
    print("1. Show Hostname")
    print("2. Show Local IP")
    print("3. Show Public IP")
    print("4. Show MAC Address")
    print("5. Check Internet Connection")
    print("6. Ping a Host")
    print("7. Check Port")
    print("8. Show All Information")
    print("9. Exit")


def get_hostname():
    hostname = socket.gethostname()
    print(f"Hostname: {hostname}")


def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET , socket.SOCK_DGRAM)
        s.connect(("8.8.8.8" , 80))
        local_ip = s.getsockname()[0]
        s.close()
        print(f"Local IP: {local_ip}")
    except:
        print("Could Not get Local IP.")


def get_public_ip():
    try:
        with urllib.request.urlopen("https://api.ipify.org") as response:
            public_ip = response.read().decode("utf-8")
            print(f"Public IP: {public_ip}")
    except Exception:
        print("Could Not get Public IP.")


def get_mac_address():
    mac = uuid.getnode()
    mac_address = ':'.join(f'{(mac >> elements) & 0xff:02x}' for elements in range(40 , -1 , -8))
    print(f"MAC Address: {mac_address}")


def check_internet():
    try:
        urllib.request.urlopen("https://www.google.com" , timeout=5)
        print("Internet Status: Connected")
    except Exception:
        print("Internet Status: Not Connected")
    

def ping_host():
    host = input("Enter host OR Ip to ping: ")
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping" , param , "4" , host]

    try:
        result = subprocess.run(command , capture_output=True , text=True)
        print(result.stdout)
        if result.returncode != 0:
            print("Ping Failed.")
    except Exception:
        print("Error While pinging host.")


def check_port():
    host = input("Enter Host: ")
    try:
        port = int(input("Enter Port: "))
        sock = socket.socket(socket.AF_INET , socket.SOCK_STREAM)
        sock.settimeout(3)
        result = sock.connect_ex((host , port))
        sock.close()

        if result == 0:
            print(f"Port {port} on {host} is OPEN")
        else:
            print(f"Port {port} on {host} is CLOSED")
    except ValueError:
        print("Invalid Port Number")
    except Exception:
        print("Error Checking port.")


def show_all_info():
    print("\n=== All Network Information ===")
    get_hostname()
    get_local_ip()
    get_public_ip()
    get_mac_address()
    check_internet()


def main():
    while True:
        show_menu()
        choice = input("Enter Your Choice: ")

        if choice == "1":
            get_hostname()
        elif choice == "2":
            get_local_ip()
        elif choice == "3":
            get_public_ip()
        elif choice == "4":
            get_mac_address()
        elif choice == "5":
            check_internet()
        elif choice == "6":
            ping_host()
        elif choice == "7":
            check_port()
        elif choice == "8":
            show_all_info()
        elif choice == "9":
            print("GoodBye :)")
            break
        else:
            print("Invalid Choice , Please Try again")


if __name__ == "__main__":
    main()