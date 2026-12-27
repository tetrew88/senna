"""extra import"""
import ipaddress
import os
import selectors
import socket
import time

"""core imports"""
from globalValues import UNKNOWN_NETWORK_PORT
from globalValues import MAX_NETWORK_PORT
from globalValues import LOCAL_NETWORK_ADDRESS
from globalValues import MAX_HOST_LENGTH
from globalValues import NETWORK_CONNECTION_TIMEOUT
from globalValues import NETWORK_WAIT_TIMEOUT
from globalValues import NETWORK_TRANSFER_TIMEOUT
from globalValues import MAX_NETWORK_TIMEOUT
from globalValues import NETWORK_SIZE_LENGTH
from globalValues import MAX_NETWORK_DATA_SIZE
from globalValues import MAX_WAITING_CONNECTIONS
from globalValues import NETWORK_KEEPALIVE_DELAY
from globalValues import NETWORK_KEEPALIVE_INTERVAL
from globalValues import NETWORK_KEEPALIVE_COUNT
from globalValues import NETWORK_CONNECTED
from globalValues import NETWORK_REFUSED
from globalValues import NETWORK_TIMEOUT
from globalValues import NETWORK_UNREACHABLE
from globalValues import NETWORK_UNKNOWN_HOST
from globalValues import UNKNOWN_RESPONSE_TIME
from globalValues import FILE_CHUNK_SIZE
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of network tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a network tool"

class NetworkTool(Tool):
    """
        class contained all basic information/functionality of a network tool:
            heritage:
                MainClass
                Tool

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
                    toolType: category/type of the tool (str: networkTool)
                    toolName: name of the tool (str: NetworkTool)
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

            (a connection is a socket of python: it is given by open_connection or accept_connection, and used by the other methods)
            (the data are not signed and not encrypted by the tool: the classes which use it must check who sends them)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NetworkTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NetworkTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NetworkTool)

                    check methods:
                        check_port_conformity: method used for check if a value can be the port of a program: a number from 1 to 65535 (return: bool)
                        check_host_conformity: method used for check if a value can be the name or the ip address of a computer (return: bool)
                        check_address_conformity: method used for check if a value is an ip address (return: bool)
                        check_timeout_conformity: method used for check if a value can be a maximum duration, in seconds: a positive number, one day at most (return: bool)
                        check_size_conformity: method used for check if a value can be the maximum size of a data, in bytes (return: bool)
                        check_connection_conformity: method used for check if a value is a connection which is not closed by senna (return: bool)

                    find methods:
                        find_host_addresses: method used for find the ip addresses of a computer from its name (return: list of str ([] if the computer is unknown))

                    get methods:
                        get_host_state: method used for know what happens when senna tries to reach a program of a computer (return: str ("connected", "refused", "timeout", "unreachable", "unknownHost", "" if a value is not conform))
                        get_host_response: method used for know what happens when senna tries to reach a program of a computer, and in how much time (return: dict ({"state": str, "responseTime": float}))
                        get_local_address: method used for get the ip address used by this computer for a connection (return: str ("" if the address is unknown))
                        get_local_port: method used for get the port used by this computer for a connection, or listened by start_listening (return: int (UNKNOWN_NETWORK_PORT if the port is unknown))
                        get_remote_address: method used for get the ip address of the other computer of a connection (return: str ("" if the address is unknown))
                        get_remote_port: method used for get the port used by the other computer of a connection (return: int (UNKNOWN_NETWORK_PORT if the port is unknown))

                    is methods:
                        is_port_open: method used for know if a program accepts the connections on a port of a computer (return: bool)
                        is_host_online: method used for know if a computer answers, even if no program listens on the port (return: bool)
                        is_connection_alive: method used for know if a connection is still open on the two sides (return: bool)

                    connection methods:
                        open_connection: method used for connect senna to a program of a computer (return: socket.socket (None if the connection is not opened))
                        start_listening: method used for open a port of this computer: the other programs can then connect to it (return: socket.socket (None if the port can not be opened))
                        accept_connection: method used for wait for the connection of another program (return: socket.socket (None if nobody connects before the timeout))
                        close_connection: method used for close a connection, or stop to listen a port (return: bool (True if it is closed))

                    data methods:
                        send_data: method used for send bytes to the other program (return: bool (True if all the data is sent))
                        receive_data: method used for wait for the bytes sent by send_data (return: bytes (None if nothing is received or if the data is refused))

                    connection protection methods:
                        try_connection: method used by open_connection and get_host_state for try to connect senna to a program of a computer (return: dict ({"connection": socket.socket or None, "state": str, "responseTime": float}))
                        configure_connection: method used for prepare a new connection: a dead computer is noticed, and the small data are sent immediately (return: bool (True if all the options are accepted by the computer))
                        send_bytes: method used by send_data for send bytes without their size (return: bool (True if all the bytes are sent))
                        receive_bytes: method used by receive_data for receive an exact number of bytes (return: bytes (shorter than asked if the timeout is reached or if the connection is lost))
    """

    def __init__(self, toolId: int = 1, toolType: str = "networkTool", toolName: str = "NetworkTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "NetworkTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NetworkTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Tool.__init__(self,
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
    """init methods"""
    """check methods"""
    @staticmethod
    def check_port_conformity(port: int):
        """
            method used for check if a value can be the port of a program: a number from 1 to 65535
            (True and False are refused: python considers them as the numbers 1 and 0)

                return:
                    bool
        """
        portIsConform = False

        if NetworkTool.check_attribute_type_conformity(port, int) and NetworkTool.check_attribute_type_conformity(port, bool) == False:
            if port >= 1 and port <= MAX_NETWORK_PORT:
                portIsConform = True

        return portIsConform

    @staticmethod
    def check_host_conformity(host: str):
        """
            method used for check if a value can be the name or the ip address of a computer
            (the spaces and the invisible characters are refused)

                return:
                    bool
        """
        hostIsConform = False

        if NetworkTool.check_attribute_type_conformity(host, str):
            if host != "" and len(host) <= MAX_HOST_LENGTH:
                hostIsConform = all(character.isprintable() and character.isspace() == False for character in host)

        return hostIsConform

    @staticmethod
    def check_address_conformity(address: str):
        """
            method used for check if a value is an ip address ("192.168.1.10", "::1"), a name is refused

                return:
                    bool
        """
        addressIsConform = False

        if NetworkTool.check_attribute_type_conformity(address, str):
            try:
                ipaddress.ip_address(address)
                addressIsConform = True
            except ValueError:
                addressIsConform = False

        return addressIsConform

    @staticmethod
    def check_timeout_conformity(timeout):
        """
            method used for check if a value can be a maximum duration, in seconds: a positive number, one day at most
            (0 is refused: a network operation always needs a little time)

                return:
                    bool
        """
        timeoutIsConform = False

        if NetworkTool.check_attribute_type_conformity(timeout, (int, float)) and NetworkTool.check_attribute_type_conformity(timeout, bool) == False:
            # nan ("not a number") is never bigger than 0: it is refused too
            if timeout > 0 and timeout <= MAX_NETWORK_TIMEOUT:
                timeoutIsConform = True

        return timeoutIsConform

    @staticmethod
    def check_size_conformity(size: int):
        """
            method used for check if a value can be the maximum size of a data, in bytes
            (the size of a data is written on 4 bytes: a bigger number can not be sent)

                return:
                    bool
        """
        sizeIsConform = False

        if NetworkTool.check_attribute_type_conformity(size, int) and NetworkTool.check_attribute_type_conformity(size, bool) == False:
            if size >= 0 and size < 256 ** NETWORK_SIZE_LENGTH:
                sizeIsConform = True

        return sizeIsConform

    @staticmethod
    def check_connection_conformity(connection: socket.socket):
        """
            method used for check if a value is a connection which is not closed by senna
            (the other computer can have closed it: see is_connection_alive)

                return:
                    bool
        """
        connectionIsConform = False

        if NetworkTool.check_attribute_type_conformity(connection, socket.socket):
            # a closed socket has the number -1
            if connection.fileno() != -1:
                connectionIsConform = True

        return connectionIsConform

    """find methods"""
    @staticmethod
    def find_host_addresses(host: str):
        """
            method used for find the ip addresses of a computer from its name
            (an ip address gives itself. The search is done by the operating system: it can last a few seconds if the name is unknown)

                return:
                    list of str ([] if the computer is unknown)
        """
        addresses = []

        if NetworkTool.check_host_conformity(host):
            try:
                for family, socketType, protocol, name, informations in socket.getaddrinfo(host, None, type=socket.SOCK_STREAM):
                    address = informations[0]

                    # some ipv6 addresses are only valid on one network card: its number is written after the address
                    if family == socket.AF_INET6 and informations[3] != 0 and "%" not in address:
                        address = f"{address}%{informations[3]}"

                    if address not in addresses:
                        addresses.append(address)
            except Exception:
                addresses = []

        return addresses

    """get methods"""
    @staticmethod
    def get_host_state(host: str, port: int, timeout: float = NETWORK_CONNECTION_TIMEOUT):
        """
            method used for know what happens when senna tries to reach a program of a computer
                - "connected": the program accepts the connections
                - "refused": the computer answers, but no program listens on this port
                - "timeout": nothing answers (computer off, or firewall)
                - "unreachable": the network does not allow to reach the computer
                - "unknownHost": the name of the computer is not found

                return:
                    str ("" if a value is not conform)
        """
        result = NetworkTool.try_connection(host, port, timeout)

        if result["connection"] is not None:
            NetworkTool.close_connection(result["connection"])

        return result["state"]

    @staticmethod
    def get_host_response(host: str, port: int, timeout: float = NETWORK_CONNECTION_TIMEOUT):
        """
            method used for know what happens when senna tries to reach a program of a computer, and in how much time
                - state: see get_host_state
                - responseTime: duration of the connection in seconds, without the search of the name of the computer
                    (UNKNOWN_RESPONSE_TIME if the program does not accept the connection: Windows waits about 2 seconds before saying that a connection is refused)

                return:
                    dict ({"state": str ("" if a value is not conform), "responseTime": float})
        """
        result = NetworkTool.try_connection(host, port, timeout)

        if result["connection"] is not None:
            NetworkTool.close_connection(result["connection"])

        return {"state": result["state"], "responseTime": result["responseTime"]}

    @staticmethod
    def get_local_address(connection: socket.socket):
        """
            method used for get the ip address used by this computer for a connection

                return:
                    str ("" if the address is unknown)
        """
        address = ""

        if NetworkTool.check_connection_conformity(connection):
            try:
                address = connection.getsockname()[0]
            except Exception:
                address = ""

        return address

    @staticmethod
    def get_local_port(connection: socket.socket):
        """
            method used for get the port used by this computer for a connection, or listened by start_listening

                return:
                    int (UNKNOWN_NETWORK_PORT if the port is unknown)
        """
        port = UNKNOWN_NETWORK_PORT

        if NetworkTool.check_connection_conformity(connection):
            try:
                port = connection.getsockname()[1]
            except Exception:
                port = UNKNOWN_NETWORK_PORT

        return port

    @staticmethod
    def get_remote_address(connection: socket.socket):
        """
            method used for get the ip address of the other computer of a connection
            (an address is not a proof of identity, and it must never be written in an event)

                return:
                    str ("" if the address is unknown)
        """
        address = ""

        if NetworkTool.check_connection_conformity(connection):
            try:
                address = connection.getpeername()[0]
            except Exception:
                address = ""

        return address

    @staticmethod
    def get_remote_port(connection: socket.socket):
        """
            method used for get the port used by the other computer of a connection

                return:
                    int (UNKNOWN_NETWORK_PORT if the port is unknown)
        """
        port = UNKNOWN_NETWORK_PORT

        if NetworkTool.check_connection_conformity(connection):
            try:
                port = connection.getpeername()[1]
            except Exception:
                port = UNKNOWN_NETWORK_PORT

        return port

    """is methods"""
    @staticmethod
    def is_port_open(host: str, port: int, timeout: float = NETWORK_CONNECTION_TIMEOUT):
        """
            method used for know if a program accepts the connections on a port of a computer

                return:
                    bool
        """
        return NetworkTool.get_host_state(host, port, timeout) == NETWORK_CONNECTED

    @staticmethod
    def is_host_online(host: str, port: int, timeout: float = NETWORK_CONNECTION_TIMEOUT):
        """
            method used for know if a computer answers, even if no program listens on the port
            (a firewall can hide a computer: it is on, but the method gives False)

                return:
                    bool
        """
        return NetworkTool.get_host_state(host, port, timeout) in (NETWORK_CONNECTED, NETWORK_REFUSED)

    @staticmethod
    def is_connection_alive(connection: socket.socket):
        """
            method used for know if a connection is still open on the two sides
                - the data which wait to be received are not lost
                - a network cable which is unplugged is only noticed after about one minute

                return:
                    bool
        """
        isAlive = False

        if NetworkTool.get_remote_port(connection) != UNKNOWN_NETWORK_PORT:
            try:
                with selectors.DefaultSelector() as selector:
                    selector.register(connection, selectors.EVENT_READ)

                    if selector.select(0) == []:
                        # nothing to read: a closed connection always has something to read, its end
                        isAlive = True
                    else:
                        # MSG_PEEK: look at the first byte without taking it, no byte means that the connection is closed
                        isAlive = connection.recv(1, socket.MSG_PEEK) != b""
            except TimeoutError as error:
                # without number: another thread has just taken the data. With a number: the other computer does not answer anymore
                isAlive = error.errno is None
            except Exception:
                isAlive = False

        return isAlive

    """connection methods"""
    @staticmethod
    def open_connection(host: str, port: int, timeout: float = NETWORK_CONNECTION_TIMEOUT):
        """
            method used for connect senna to a program of a computer
            (get_host_state gives the reason of a failure)

                return:
                    socket.socket (None if the connection is not opened)
        """
        return NetworkTool.try_connection(host, port, timeout)["connection"]

    @staticmethod
    def start_listening(port: int, address: str = LOCAL_NETWORK_ADDRESS):
        """
            method used for open a port of this computer: the other programs can then connect to it
                - port: 0 for let the computer choose a free port, get_local_port gives it
                - address: address of this computer on which the port is opened
                    "127.0.0.1": only the programs of this computer can connect
                    "0.0.0.0": all the computers of the network can connect

                return:
                    socket.socket (None if the port can not be opened)
        """
        listener = None
        portIsConform = NetworkTool.check_port_conformity(port)

        # 0 is only accepted here: python considers False as the number 0, it is refused
        if NetworkTool.check_attribute_type_conformity(port, int) and NetworkTool.check_attribute_type_conformity(port, bool) == False:
            if port == 0:
                portIsConform = True

        if portIsConform:
            if NetworkTool.check_address_conformity(address):
                newListener = None

                try:
                    if ipaddress.ip_address(address).version == 6:
                        newListener = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
                        # same behaviour on all the systems: an ipv6 address never receives the ipv4 connections
                        newListener.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 1)
                    else:
                        newListener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

                    if os.name == "nt":
                        # on Windows, another program could take a port already used: it is forbidden here
                        newListener.setsockopt(socket.SOL_SOCKET, getattr(socket, "SO_EXCLUSIVEADDRUSE", -5), 1)
                    else:
                        # on Linux and macOS, a program which restarts can use its port again immediately
                        newListener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

                    newListener.bind((address, port))
                    newListener.listen(MAX_WAITING_CONNECTIONS)
                    listener = newListener
                except Exception:
                    NetworkTool.close_connection(newListener)

        return listener

    @staticmethod
    def accept_connection(listener: socket.socket, timeout: float = NETWORK_WAIT_TIMEOUT):
        """
            method used for wait for the connection of another program
            (listener: given by start_listening. It stays open: the method can be called again for the next connection)

                return:
                    socket.socket (None if nobody connects before the timeout)
        """
        connection = None

        if NetworkTool.check_connection_conformity(listener) and NetworkTool.check_timeout_conformity(timeout):
            try:
                listener.settimeout(timeout)
                connection = listener.accept()[0]
                NetworkTool.configure_connection(connection)
            except Exception:
                connection = None

        return connection

    @staticmethod
    def close_connection(connection: socket.socket):
        """
            method used for close a connection, or stop to listen a port
            (a connection already closed can be closed again without problem)

                return:
                    bool (True if it is closed)
        """
        success = False

        if NetworkTool.check_attribute_type_conformity(connection, socket.socket):
            try:
                # tell the end to the other computer, and wake up a thread which waits for a data
                connection.shutdown(socket.SHUT_RDWR)
            except Exception:
                # the connection is already lost, or it is a listened port
                pass

            try:
                connection.close()
                success = True
            except Exception:
                success = False

        return success

    """data methods"""
    @staticmethod
    def send_data(connection: socket.socket, data: bytes, timeout: float = NETWORK_TRANSFER_TIMEOUT, maxSize: int = MAX_NETWORK_DATA_SIZE):
        """
            method used for send bytes to the other program, which receives them with receive_data
                - an empty data (b"") is accepted: it allows to say "i am still there"
                - a data which is not conform or too big is refused, and the connection stays open
                - if the sending fails, the connection is closed: the other program could have received only a part of the data
                - only one thread can send at the same time on a connection
                - True does not mean that the other program has read the data: it must answer for confirm it

                return:
                    bool (True if all the data is sent)
        """
        success = False

        if NetworkTool.check_connection_conformity(connection) and NetworkTool.check_timeout_conformity(timeout):
            if NetworkTool.check_attribute_type_conformity(data, bytes) and NetworkTool.check_size_conformity(maxSize):
                if len(data) <= maxSize:
                    dataSize = len(data).to_bytes(NETWORK_SIZE_LENGTH, "big")
                    success = NetworkTool.send_bytes(connection, dataSize + data, timeout)

                    if success == False:
                        NetworkTool.close_connection(connection)

        return success

    @staticmethod
    def receive_data(connection: socket.socket, timeout: float = NETWORK_WAIT_TIMEOUT, maxSize: int = MAX_NETWORK_DATA_SIZE):
        """
            method used for wait for the bytes sent by send_data
                - timeout: maximum duration of the wait. When the data begins to arrive, NETWORK_TRANSFER_TIMEOUT is given for each of its two parts (size, content)
                - if nothing arrives before the timeout, the connection stays open: the method can be called again
                - if the data is too big, incomplete or too slow, the connection is closed: the next data could not be read
                - only one thread can receive at the same time on a connection

                return:
                    bytes (None if nothing is received or if the data is refused, is_connection_alive allows to know if the connection is lost)
        """
        data = None

        if NetworkTool.check_connection_conformity(connection) and NetworkTool.check_timeout_conformity(timeout) and NetworkTool.check_size_conformity(maxSize):
            sizeBytes = NetworkTool.receive_bytes(connection, 1, timeout)

            if len(sizeBytes) == 1:
                sizeBytes = sizeBytes + NetworkTool.receive_bytes(connection, NETWORK_SIZE_LENGTH - 1, NETWORK_TRANSFER_TIMEOUT)

                if len(sizeBytes) == NETWORK_SIZE_LENGTH:
                    dataSize = int.from_bytes(sizeBytes, "big")

                    # the size is written by the other computer: it is checked before anything is received
                    if dataSize <= maxSize:
                        receivedData = NetworkTool.receive_bytes(connection, dataSize, NETWORK_TRANSFER_TIMEOUT)

                        if len(receivedData) == dataSize:
                            data = receivedData

                if data is None:
                    NetworkTool.close_connection(connection)

        return data

    """connection protection methods"""
    @staticmethod
    def try_connection(host: str, port: int, timeout: float = NETWORK_CONNECTION_TIMEOUT):
        """
            method used by open_connection and get_host_state for try to connect senna to a program of a computer
            (a computer can have several addresses: they are tried one after the other, and they share the timeout)

                return:
                    dict ({"connection": socket.socket (None if it is not opened), "state": str, see get_host_state, "responseTime": float, see get_host_response})
        """
        connection = None
        state = ""
        responseTime = UNKNOWN_RESPONSE_TIME

        if NetworkTool.check_host_conformity(host) and NetworkTool.check_port_conformity(port) and NetworkTool.check_timeout_conformity(timeout):
            state = NETWORK_UNKNOWN_HOST
            addresses = NetworkTool.find_host_addresses(host)

            for address in addresses:
                if connection is None:
                    # perf_counter: the most precise clock of the computer
                    startTime = time.perf_counter()

                    try:
                        connection = socket.create_connection((address, port), timeout / len(addresses))
                        responseTime = time.perf_counter() - startTime
                        NetworkTool.configure_connection(connection)
                        state = NETWORK_CONNECTED
                    except ConnectionRefusedError:
                        state = NETWORK_REFUSED
                    except TimeoutError:
                        # an address which refused is more precise: the computer is on
                        if state != NETWORK_REFUSED:
                            state = NETWORK_TIMEOUT
                    except Exception:
                        if state not in (NETWORK_REFUSED, NETWORK_TIMEOUT):
                            state = NETWORK_UNREACHABLE

        return {"connection": connection, "state": state, "responseTime": responseTime}

    @staticmethod
    def configure_connection(connection: socket.socket):
        """
            method used for prepare a new connection: a dead computer is noticed, and the small data are sent immediately
            (an option refused by the computer is ignored: the connection works without it)

                return:
                    bool (True if all the options are accepted by the computer)
        """
        success = False

        if NetworkTool.check_connection_conformity(connection):
            success = True
            options = [
                (socket.IPPROTO_TCP, socket.TCP_NODELAY, 1),
                (socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
            ]

            # these options do not exist on all the systems, and the first one has another name on macOS
            for optionName, value in [("TCP_KEEPIDLE", NETWORK_KEEPALIVE_DELAY), ("TCP_KEEPALIVE", NETWORK_KEEPALIVE_DELAY), ("TCP_KEEPINTVL", NETWORK_KEEPALIVE_INTERVAL), ("TCP_KEEPCNT", NETWORK_KEEPALIVE_COUNT)]:
                if hasattr(socket, optionName):
                    options.append((socket.IPPROTO_TCP, getattr(socket, optionName), value))

            for level, option, value in options:
                try:
                    connection.setsockopt(level, option, value)
                except Exception:
                    success = False

        return success

    @staticmethod
    def send_bytes(connection: socket.socket, data: bytes, timeout: float):
        """
            method used by send_data for send bytes without their size

                return:
                    bool (True if all the bytes are sent)
        """
        success = False

        if NetworkTool.check_connection_conformity(connection) and NetworkTool.check_attribute_type_conformity(data, bytes) and NetworkTool.check_timeout_conformity(timeout):
            # monotonic: this clock is not modified when the hour of the computer is corrected
            endTime = time.monotonic() + timeout
            remainingTime = timeout
            sentSize = 0
            isLost = False

            while sentSize < len(data) and isLost == False and remainingTime > 0:
                try:
                    connection.settimeout(remainingTime)
                    sentSize = sentSize + connection.send(data[sentSize:sentSize + FILE_CHUNK_SIZE])
                except TimeoutError:
                    # the end of the sending is decided by the clock: another thread can have changed the timeout of the connection
                    pass
                except Exception:
                    isLost = True

                remainingTime = endTime - time.monotonic()

            success = sentSize == len(data)

        return success

    @staticmethod
    def receive_bytes(connection: socket.socket, size: int, timeout: float):
        """
            method used by receive_data for receive an exact number of bytes
            (the bytes arrive in several parts: they are put together. If the connection is lost, it is closed)

                return:
                    bytes (shorter than asked if the timeout is reached or if the connection is lost)
        """
        data = bytearray()

        if NetworkTool.check_connection_conformity(connection) and NetworkTool.check_size_conformity(size) and NetworkTool.check_timeout_conformity(timeout):
            # monotonic: this clock is not modified when the hour of the computer is corrected
            endTime = time.monotonic() + timeout
            remainingTime = timeout
            isLost = False

            while len(data) < size and isLost == False and remainingTime > 0:
                try:
                    connection.settimeout(remainingTime)
                    receivedPart = connection.recv(min(size - len(data), FILE_CHUNK_SIZE))

                    if receivedPart == b"":
                        # the other computer has closed the connection
                        isLost = True
                    else:
                        data.extend(receivedPart)
                except TimeoutError:
                    # the end of the wait is decided by the clock: another thread can have changed the timeout of the connection
                    pass
                except Exception:
                    isLost = True

                remainingTime = endTime - time.monotonic()

            if isLost:
                NetworkTool.close_connection(connection)

        return bytes(data)