print("Hello, Git!")
from netmiko import ConnectHandler

def acces_netmiko():
    # Paramètres d'accès Cisco C8000V
    routeur = {
        "device_type": "cisco_ios",
        "host": "sandbox-iosxr-1.cisco.com",
        "username": "admin",
        "password": "C1sco12345",
        "port": 22,
    }

    # Connexion au routeur
    connexion = ConnectHandler(**routeur)

    # Affiche la date coté routeur
    print("=== Date du routeur ===")
    print(connexion.send_command("show clock"))

    # Affiche les interfaces du routeur dans un fichier interfaces.txt
    interfaces = connexion.send_command("show ip interface brief")
    with open("interfaces.txt", "w") as fichier:
        fichier.write(interfaces)

    print("Les interfaces ont été enregistrées dans interfaces.txt")

    connexion.disconnect()


# Programme principal
print("Hello, Git!")
acces_netmiko()