"""extra import"""
import ipaddress
import json
import os
import platform
import re
import socket
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor, wait
from datetime import datetime, timezone

import psutil

"""core imports"""
from globalValues import ALL_NETWORK_ADDRESSES
from globalValues import BYTES_ENCODING
from globalValues import HOST_REACHABLE
from globalValues import MAX_MESSAGE_AGE
from globalValues import MAX_NAME_SEARCHES
from globalValues import MAX_NETWORK_ANNOUNCEMENT_SIZE
from globalValues import MAX_SEARCHED_ADDRESSES
from globalValues import NETWORK_ANNOUNCEMENT_INTERVAL
from globalValues import NETWORK_ANNOUNCEMENT_MARK
from globalValues import NETWORK_COMMAND_TIMEOUT
from globalValues import NETWORK_DISCOVERY_DURATION
from globalValues import NETWORK_DISCOVERY_PORT
from globalValues import NETWORK_NAMES_TIMEOUT
from globalValues import NETWORK_SEARCH_DELAY
from globalValues import NETWORK_SEARCH_GROUP_SIZE
from globalValues import NETWORK_SEARCH_PAUSE
from globalValues import NETWORK_SEARCH_PORT
from classes.networks.hosts.externalHost import ExternalHost
from classes.networks.hosts.sennaHost import SennaHost
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.networkTools.networkTool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of network discovery tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functionality of a network discovery tool"

class NetworkDiscoveryTool(NetworkTool):
    """
        class contained all basic information/functionality of a network discovery tool: it finds the computers of the local network

            two families of computers, daughters of Host:
                SennaHost: a program which uses senna. It announces itself every few seconds to all the network, and the tool listens
                ExternalHost: another computer (internet box, television, phone...). It says nothing: the tool tries all the addresses of the network

            example:
                for host in NetworkDiscoveryTool.find_hosts(secretKey):
                    print(host.className, host.hostName, host.hostAddress)

            heritage:
                MainClass
                Tool
                NetworkTool

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str: networkDiscoveryTool)
                    toolName: name of the tool (str: NetworkDiscoveryTool)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            (the announcements are encrypted with the secret key: a stranger can not read them, and can not pretend to be a program of senna)
            (only the local networks of the computer are used, in ipv4: a computer behind an internet box or in another network is not found)
            (some wifi networks, as the ones of the guests, forbid the computers to see each other)
            (Windows can ask an authorization the first time a program listens to the announcements)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NetworkDiscoveryTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NetworkDiscoveryTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NetworkDiscoveryTool)

                    find methods:
                        find_hosts: method used for find all the computers of the local network (return: list of Host (SennaHost and ExternalHost))
                        find_senna_hosts: method used for find the programs which use senna (return: list of SennaHost)
                        find_senna_host: method used for find a program which uses senna from its name (return: SennaHost (None if it is not found))
                        find_external_hosts: method used for find the computers which do not use senna (return: list of ExternalHost)

                    get methods:
                        get_local_networks: method used for get the local networks of this computer (return: list of dict ({"address": str, "network": ipaddress.IPv4Network}))
                        get_searched_addresses: method used for get the addresses to try on a network (return: list of str)
                        get_neighbors: method used for get the computers seen a short time ago by the network cards (return: dict ({address: mac address}))
                        get_host_names: method used for get the names of several computers from their addresses (return: dict ({address: name}))

                    is methods:
                        is_local_address: method used for know if an address is the one of the computer itself, not visible from the network (return: bool)
                        is_computer_mac_address: method used for know if a mac address is the one of a computer (return: bool)

                    announcement methods:
                        send_announcement: method used for announce a program to all the computers of the local network (return: bool (True if it is sent on a network or more))
                        repeat_announcements: method executed in the background by NetworkServer and NetworkClient, it announces a program until its stop (return: None)
                        start_listening_announcements: method used for open the port which receives the announcements (return: socket.socket (None if the port can not be opened))
                        receive_announcement: method used for wait for the announcement of a program (return: SennaHost (None if nothing good is received before the timeout))
                        create_announcement: method used by send_announcement for write an encrypted announcement (return: bytes (b"" if a value is not conform))
                        read_announcement: method used by receive_announcement for check and read an announcement (return: SennaHost (None if it is refused))

                    search protection methods:
                        wake_up_addresses: method used by find_external_hosts for try all the addresses of a network (return: None)
                        read_linux_neighbors: method used by get_neighbors for read the file of Linux (return: dict ({address: mac address}))
                        read_command_neighbors: method used by get_neighbors for read the text of the arp command of Windows and macOS (return: dict ({address: mac address}))
                        find_host_name: method used by get_host_names for ask to the network the name of a computer (return: str ("" if it is unknown))
    """

    def __init__(self, toolId: int = 1, toolType: str = "networkDiscoveryTool", toolName: str = "NetworkDiscoveryTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "NetworkDiscoveryTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NetworkDiscoveryTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            NetworkTool.__init__(self,
                                 toolId=toolId,
                                 toolType=toolType,
                                 toolName=toolName,
                                 toolVersion=toolVersion,
                                 toolConfig=toolConfig,
                                 id=id,
                                 readOnly=readOnly,
                                 classType=classType,
                                 description=description,
                                 extraData=extraData,
                                 classId=classId,
                                 classLevel=classLevel,
                                 classCode=classCode,
                                 className=className,
                                 isActive=isActive,
                                 instanceVersion=instanceVersion,
                                 classDescription=classDescription,
                                 tags=tags,
                                 sourceName=sourceName,
                                 timeToLive=timeToLive,
                                 priority=priority
                                 )
        except Exception as error:
            raise error

    ###static methods###
    """find methods"""
    @staticmethod
    def find_hosts(secretKey: str = "", duration: float = NETWORK_DISCOVERY_DURATION):
        """
            method used for find all the computers of the local network: first the programs which use senna, then the other computers
                - secretKey: key shared by the programs, "" for not search them (their computers are then in the list as ExternalHost)
                - duration: duration of the wait of the announcements in seconds, the search of the other computers can last a little longer
                - this computer is not in the list, but its programs which use senna are

                return:
                    list of Host (SennaHost and ExternalHost, [] if nothing is found or if a value is not conform)
        """
        hosts = []

        if NetworkDiscoveryTool.check_timeout_conformity(duration):
            limit = time.monotonic() + duration
            sennaHosts = {}
            sennaAddresses = []

            # the announcements wait in the port during the search of the other computers
            listener = None

            if EncryptionTool.check_secret_key_conformity(secretKey):
                listener = NetworkDiscoveryTool.start_listening_announcements()

            externalHosts = NetworkDiscoveryTool.find_external_hosts()

            if listener is not None:
                # one try at least: the search of the other computers can be longer than the duration
                host = NetworkDiscoveryTool.receive_announcement(listener, secretKey, max(NETWORK_SEARCH_PAUSE, limit - time.monotonic()))

                while host is not None:
                    # a computer connected with a cable and with the wifi announces its program one time on each of them
                    sennaHosts.setdefault(host.hostName, host)
                    sennaAddresses.append(host.hostAddress)
                    host = NetworkDiscoveryTool.receive_announcement(listener, secretKey, max(NETWORK_SEARCH_PAUSE, limit - time.monotonic()))

                    if time.monotonic() > limit + NETWORK_DISCOVERY_DURATION:
                        # a program which announces itself without pause can not block the method
                        host = None

                NetworkDiscoveryTool.close_connection(listener)

            hosts = [sennaHosts[name] for name in sorted(sennaHosts.keys())]
            hosts += [host for host in externalHosts if host.hostAddress not in sennaAddresses]

        return hosts

    @staticmethod
    def find_senna_hosts(secretKey: str, duration: float = NETWORK_DISCOVERY_DURATION):
        """
            method used for find the programs which use senna: it listens to their announcements during all the duration
            (the programs of this computer are found too, if they are visible from the network)

                return:
                    list of SennaHost (in alphabetical order, [] if nothing is found or if a value is not conform)
        """
        sennaHosts = {}

        if NetworkDiscoveryTool.check_timeout_conformity(duration) and EncryptionTool.check_secret_key_conformity(secretKey):
            listener = NetworkDiscoveryTool.start_listening_announcements()

            if listener is not None:
                limit = time.monotonic() + duration

                while time.monotonic() < limit:
                    host = NetworkDiscoveryTool.receive_announcement(listener, secretKey, max(NETWORK_SEARCH_PAUSE, limit - time.monotonic()))

                    if host is not None:
                        sennaHosts.setdefault(host.hostName, host)

                NetworkDiscoveryTool.close_connection(listener)

        return [sennaHosts[name] for name in sorted(sennaHosts.keys())]

    @staticmethod
    def find_senna_host(name: str, secretKey: str, duration: float = NETWORK_DISCOVERY_DURATION):
        """
            method used for find a program which uses senna from its name: it ends as soon as the program is found

                example:
                    NetworkDiscoveryTool.find_senna_host("homeAutomationSystem", secretKey)

                return:
                    SennaHost (None if the program is not found before the end of the duration)
        """
        foundHost = None

        if NetworkDiscoveryTool.check_timeout_conformity(duration) and EncryptionTool.check_secret_key_conformity(secretKey):
            listener = NetworkDiscoveryTool.start_listening_announcements()

            if listener is not None:
                limit = time.monotonic() + duration

                while foundHost is None and time.monotonic() < limit:
                    host = NetworkDiscoveryTool.receive_announcement(listener, secretKey, max(NETWORK_SEARCH_PAUSE, limit - time.monotonic()))

                    if host is not None and host.hostName == name:
                        foundHost = host

                NetworkDiscoveryTool.close_connection(listener)

        return foundHost

    @staticmethod
    def find_external_hosts(findNames: bool = True):
        """
            method used for find the computers of the local network, without knowing if they use senna
                - each address of the network receives an empty data: a computer which is on must then give its mac address, even with a firewall
                - no port is tried, and nothing is changed on the computers
                - a computer which has just been turned off can stay in the list during a few minutes
                - findNames: False for not search the names, the method is faster
                - the method lasts a few seconds

                return:
                    list of ExternalHost (sorted by address, without this computer, [] if nothing is found)
        """
        hosts = []
        networks = NetworkDiscoveryTool.get_local_networks()

        if networks != []:
            ownAddresses = [network["address"] for network in networks]

            for network in networks:
                NetworkDiscoveryTool.wake_up_addresses(network["address"], NetworkDiscoveryTool.get_searched_addresses(network))

            # the computers need a little time for answer
            time.sleep(NETWORK_SEARCH_DELAY)
            neighbors = NetworkDiscoveryTool.get_neighbors()
            addresses = []

            for address in neighbors.keys():
                for network in networks:
                    ipAddress = ipaddress.IPv4Address(address)
                    isReserved = ipAddress in (network["network"].network_address, network["network"].broadcast_address)

                    if ipAddress in network["network"] and isReserved == False and address not in ownAddresses and address not in addresses:
                        addresses.append(address)

            addresses.sort(key=ipaddress.IPv4Address)
            names = {}

            if findNames:
                names = NetworkDiscoveryTool.get_host_names(addresses)

            for address in addresses:
                hosts.append(ExternalHost(
                    externalHostMacAddress=neighbors[address],
                    hostName=names.get(address, ""),
                    hostAddress=address,
                    hostState=HOST_REACHABLE,
                    hostLastResponseDatetime=datetime.now(timezone.utc),
                    readOnly=False
                ))

        return hosts

    """get methods"""
    @staticmethod
    def get_local_networks():
        """
            method used for get the local networks of this computer: one for each network card which is on and has a private ipv4 address
            (a public address is ignored: senna never searches on internet)

                return:
                    list of dict ({"address": str (address of this computer), "network": ipaddress.IPv4Network}), [] if there is no network
        """
        networks = []

        try:
            cardsAddresses = psutil.net_if_addrs()
            cardsStatus = psutil.net_if_stats()

            for cardName in cardsAddresses.keys():
                if cardName in cardsStatus.keys() and cardsStatus[cardName].isup:
                    for cardAddress in cardsAddresses[cardName]:
                        if cardAddress.family == socket.AF_INET and cardAddress.netmask:
                            card = ipaddress.IPv4Interface(f"{cardAddress.address}/{cardAddress.netmask}")

                            # 31 and 32: connection between two computers only (VPN), there is nothing to search
                            if card.ip.is_private and card.ip.is_loopback == False and card.network.prefixlen < 31:
                                networks.append({"address": str(card.ip), "network": card.network})
        except Exception:
            networks = []

        return networks

    @staticmethod
    def get_searched_addresses(network: dict):
        """
            method used for get the addresses to try on a network
            (network: given by get_local_networks. If it is too big, only the 256 addresses around this computer are tried)

                return:
                    list of str (without the address of this computer)
        """
        searchedNetwork = network["network"]

        if searchedNetwork.num_addresses > MAX_SEARCHED_ADDRESSES:
            searchedNetwork = ipaddress.IPv4Interface(f"{network['address']}/24").network

        return [str(address) for address in searchedNetwork.hosts() if str(address) != network["address"]]

    @staticmethod
    def get_neighbors():
        """
            method used for get the computers seen a short time ago by the network cards of this computer
            (the system keeps this list by itself: on Linux it is a file, on Windows and macOS the command arp gives it)

                return:
                    dict ({address: mac address}, {} if the list can not be read)
        """
        neighbors = {}

        try:
            if platform.system() == "Linux":
                with open("/proc/net/arp", "r", encoding=BYTES_ENCODING) as file:
                    neighbors = NetworkDiscoveryTool.read_linux_neighbors(file.read())
            else:
                command = ["/usr/sbin/arp", "-an"]

                if platform.system() == "Windows":
                    command = [os.path.join(os.environ.get("SystemRoot", "C:\\Windows"), "System32", "arp.exe"), "-a"]

                result = subprocess.run(
                    command,
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.DEVNULL,
                    timeout=NETWORK_COMMAND_TIMEOUT,
                    creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)
                )

                # replace: only the numbers are used, a letter with an accent which can not be read is not a problem
                neighbors = NetworkDiscoveryTool.read_command_neighbors(result.stdout.decode(BYTES_ENCODING, errors="replace"))
        except Exception:
            neighbors = {}

        return neighbors

    @staticmethod
    def get_host_names(addresses: list, timeout: float = NETWORK_NAMES_TIMEOUT):
        """
            method used for get the names of several computers from their addresses, at the same time
            (the internet box generally knows them. timeout: maximum duration in seconds, the names which are not found before are "")

                return:
                    dict ({address: name ("" if it is unknown)})
        """
        names = {}

        for address in addresses:
            names[address] = ""

        if addresses != [] and NetworkDiscoveryTool.check_timeout_conformity(timeout):
            # executor: it gives each address to a thread
            executor = ThreadPoolExecutor(max_workers=min(len(addresses), MAX_NAME_SEARCHES))

            try:
                works = {}

                for address in addresses:
                    works[address] = executor.submit(NetworkDiscoveryTool.find_host_name, address)

                wait(works.values(), timeout)

                for address in works.keys():
                    if works[address].done():
                        names[address] = works[address].result()
            finally:
                # the searches which are too long are not waited, the ones which are not started are cancelled
                executor.shutdown(wait=False, cancel_futures=True)

        return names

    """is methods"""
    @staticmethod
    def is_local_address(address: str):
        """
            method used for know if an address is the one of the computer itself ("127.0.0.1", "::1", "localhost"): nobody can use it from the network

                return:
                    bool
        """
        isLocal = False

        if NetworkDiscoveryTool.check_address_conformity(address):
            isLocal = ipaddress.ip_address(address).is_loopback

        elif address == "localhost":
            isLocal = True

        return isLocal

    @staticmethod
    def is_computer_mac_address(macAddress: str):
        """
            method used for know if a mac address is the one of a computer
            (refused: only zeros (no answer), and the addresses which speak to several computers, their first number is odd)

                return:
                    bool
        """
        isComputer = False

        if ExternalHost.check_mac_address_conformity(macAddress):
            isComputer = macAddress != "00:00:00:00:00:00" and int(macAddress[:2], 16) % 2 == 0

        return isComputer

    """announcement methods"""
    @staticmethod
    def send_announcement(name: str, role: str, port: int, secretKey: str, address: str = ALL_NETWORK_ADDRESSES):
        """
            method used for announce a program to all the computers of the local network, one time
                - name: name of the program
                - role: SENNA_HOST_SERVER, SENNA_HOST_CLIENT, or the role chosen by a mod
                - port: port listened by the program, UNKNOWN_NETWORK_PORT if it does not listen
                - secretKey: key shared by the programs, only the ones which know it can read the announcement
                - address: address of this computer used by the program, "0.0.0.0" for announce it on all its networks

                return:
                    bool (True if the announcement is sent on a network or more, it does not mean that somebody has received it)
        """
        success = False

        for network in NetworkDiscoveryTool.get_local_networks():
            if address in (ALL_NETWORK_ADDRESSES, network["address"]):
                data = NetworkDiscoveryTool.create_announcement(name, role, port, secretKey, network["address"])

                if data != b"":
                    sender = None

                    try:
                        sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                        # broadcast: the last address of a network, all its computers receive what is sent to it
                        sender.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
                        sender.bind((network["address"], 0))
                        sender.sendto(data, (str(network["network"].broadcast_address), NETWORK_DISCOVERY_PORT))
                        success = True
                    except Exception:
                        # this network is cut: the program is announced on the other ones
                        pass

                    NetworkDiscoveryTool.close_connection(sender)

        return success

    @staticmethod
    def repeat_announcements(name: str, role: str, port: int, secretKey: str, address: str, stopRequest: threading.Event):
        """
            method executed in the background by NetworkServer and NetworkClient: it announces a program every few seconds until its stop
            (the networks are read again each time: a cable plugged later is used immediately)

                return:
                    None
        """
        while stopRequest.is_set() == False:
            NetworkDiscoveryTool.send_announcement(name, role, port, secretKey, address)
            stopRequest.wait(NETWORK_ANNOUNCEMENT_INTERVAL)

    @staticmethod
    def start_listening_announcements():
        """
            method used for open the port which receives the announcements
            (several programs of the same computer can open it at the same time: each one receives all the announcements)

                return:
                    socket.socket (None if the port can not be opened, close it with close_connection)
        """
        listener = None
        newListener = None

        try:
            newListener = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            newListener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

            # macOS also needs this option for share the port
            if platform.system() == "Darwin":
                newListener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)

            newListener.bind((ALL_NETWORK_ADDRESSES, NETWORK_DISCOVERY_PORT))
            listener = newListener
        except Exception:
            NetworkDiscoveryTool.close_connection(newListener)

        return listener

    @staticmethod
    def receive_announcement(listener: socket.socket, secretKey: str, timeout: float = NETWORK_DISCOVERY_DURATION):
        """
            method used for wait for the announcement of a program which uses senna
            (listener: given by start_listening_announcements. The bad announcements are ignored, the wait continues after them)

                return:
                    SennaHost (None if nothing good is received before the timeout)
        """
        host = None

        if NetworkDiscoveryTool.check_connection_conformity(listener) and NetworkDiscoveryTool.check_timeout_conformity(timeout):
            limit = time.monotonic() + timeout
            remainingTime = timeout

            while host is None and remainingTime > 0:
                try:
                    listener.settimeout(remainingTime)
                    # one byte more than the maximum: a data which is too big is noticed
                    data, sender = listener.recvfrom(MAX_NETWORK_ANNOUNCEMENT_SIZE + 1)
                    host = NetworkDiscoveryTool.read_announcement(data, sender[0], secretKey)
                except TimeoutError:
                    pass
                except Exception:
                    # Windows gives an error for a data which is too big, the port stays good. A closed port ends the wait
                    if NetworkDiscoveryTool.check_connection_conformity(listener) == False:
                        limit = time.monotonic()

                    # without pause, an error which comes back again and again would overload the processor
                    time.sleep(NETWORK_SEARCH_PAUSE)

                remainingTime = limit - time.monotonic()

        return host

    @staticmethod
    def create_announcement(name: str, role: str, port: int, secretKey: str, address: str):
        """
            method used by send_announcement for write an encrypted announcement
            (the address is written in it: somebody who copies the announcement can not send it again from another computer)

                return:
                    bytes (b"" if a value is not conform)
        """
        announcement = b""

        try:
            computerName = socket.gethostname()

            if SennaHost.check_name_conformity(computerName) == False:
                computerName = ""

            # a value which is not conform is refused by the SennaHost, like it would be by the receiver
            host = SennaHost(hostName=name, hostAddress=address, hostPort=port, sennaHostRole=role, sennaHostComputerName=computerName)

            if host.hostName != "" and NetworkDiscoveryTool.check_address_conformity(address):
                data = {
                    "type": NETWORK_ANNOUNCEMENT_MARK,
                    "name": host.hostName,
                    "role": host.sennaHostRole,
                    "port": host.hostPort,
                    "computerName": host.sennaHostComputerName,
                    "address": host.hostAddress,
                    "datetime": datetime.now(timezone.utc).isoformat()
                }

                encryptedData = EncryptionTool.encrypt_data(json.dumps(data).encode(BYTES_ENCODING), secretKey)

                if len(encryptedData) <= MAX_NETWORK_ANNOUNCEMENT_SIZE:
                    announcement = encryptedData
        except Exception:
            announcement = b""

        return announcement

    @staticmethod
    def read_announcement(data: bytes, address: str, secretKey: str):
        """
            method used by receive_announcement for check and read an announcement
                - address: address from which the data was received
                - refused: other secret key, data modified, too big, too old, or sent from another address than the one written in it

                return:
                    SennaHost (None if the announcement is refused)
        """
        host = None

        try:
            if len(data) <= MAX_NETWORK_ANNOUNCEMENT_SIZE:
                decryptedData = EncryptionTool.decrypt_data(data, secretKey)

                if decryptedData is not None:
                    announcement = json.loads(decryptedData.decode(BYTES_ENCODING))
                    age = (datetime.now(timezone.utc) - datetime.fromisoformat(announcement["datetime"])).total_seconds()

                    # abs: the clock of the other computer can be a little in advance
                    if announcement["type"] == NETWORK_ANNOUNCEMENT_MARK and announcement["address"] == address and abs(age) <= MAX_MESSAGE_AGE:
                        if announcement["name"] != "":
                            host = SennaHost(
                                sennaHostRole=announcement["role"],
                                sennaHostComputerName=announcement["computerName"],
                                hostName=announcement["name"],
                                hostAddress=address,
                                hostPort=announcement["port"],
                                hostState=HOST_REACHABLE,
                                hostLastResponseDatetime=datetime.now(timezone.utc),
                                readOnly=False
                            )
        except Exception:
            host = None

        return host

    """search protection methods"""
    @staticmethod
    def wake_up_addresses(ownAddress: str, addresses: list):
        """
            method used by find_external_hosts for try all the addresses of a network: the system must ask the mac address of each one before sending the data
            (ownAddress: address of this computer on this network)

                return:
                    None
        """
        sender = None

        try:
            sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sender.bind((ownAddress, 0))

            for position in range(len(addresses)):
                try:
                    sender.sendto(b"", (addresses[position], NETWORK_SEARCH_PORT))
                except Exception:
                    # an address which can not be tried does not prevent the other ones
                    pass

                if position % NETWORK_SEARCH_GROUP_SIZE == NETWORK_SEARCH_GROUP_SIZE - 1:
                    time.sleep(NETWORK_SEARCH_PAUSE)
        except Exception:
            # this network is cut
            pass

        NetworkDiscoveryTool.close_connection(sender)

    @staticmethod
    def read_linux_neighbors(text: str):
        """
            method used by get_neighbors for read the file of Linux

                example of line:
                    "192.168.1.1      0x1         0x2         a4:2b:b0:01:02:03     *        eth0"

                return:
                    dict ({address: mac address})
        """
        neighbors = {}

        # the first line contains the titles
        for line in text.splitlines()[1:]:
            parts = line.split()

            # 0x2 in the third part: the computer has answered
            if len(parts) >= 4 and int(parts[2], 16) & 2:
                if NetworkDiscoveryTool.check_address_conformity(parts[0]) and NetworkDiscoveryTool.is_computer_mac_address(parts[3].lower()):
                    neighbors[parts[0]] = parts[3].lower()

        return neighbors

    @staticmethod
    def read_command_neighbors(text: str):
        """
            method used by get_neighbors for read the text of the command arp: only the numbers are read, the words change with the language

                examples of line:
                    Windows: "  192.168.1.1           a4-2b-b0-01-02-03     dynamique"
                    macOS: "? (192.168.1.1) at a4:2b:b0:1:2:3 on en0 ifscope [ethernet]"

                return:
                    dict ({address: mac address})
        """
        neighbors = {}

        for line in text.splitlines():
            address = re.search(r"\d{1,3}(\.\d{1,3}){3}", line)
            macAddress = re.search(r"\b[0-9a-fA-F]{1,2}([:-][0-9a-fA-F]{1,2}){5}\b", line)

            if address is not None and macAddress is not None:
                # macOS does not write the first 0 of a number: "1" is "01"
                numbers = re.split("[:-]", macAddress.group().lower())
                formattedMacAddress = ":".join(number.zfill(2) for number in numbers)

                if NetworkDiscoveryTool.check_address_conformity(address.group()) and NetworkDiscoveryTool.is_computer_mac_address(formattedMacAddress):
                    neighbors[address.group()] = formattedMacAddress

        return neighbors

    @staticmethod
    def find_host_name(address: str):
        """
            method used by get_host_names for ask to the network the name of a computer

                return:
                    str ("" if the name is unknown or not conform)
        """
        name = ""

        try:
            foundName = socket.gethostbyaddr(address)[0]

            # some networks write the address in the name when it is unknown: an address must never be in an event
            if ExternalHost.check_name_conformity(foundName) and address not in foundName:
                name = foundName
        except Exception:
            name = ""

        return name
