"""extra import"""
import os
import socket
import threading
from datetime import datetime, timezone

"""core imports"""
from globalValues import NETWORK_SERVER_PORT
from globalValues import MAX_NETWORK_SERVER_CLIENTS
from globalValues import MAX_NETWORK_NAME_LENGTH
from globalValues import NETWORK_IDENTIFICATION_TIMEOUT
from globalValues import NETWORK_SERVER_LISTEN_INTERVAL
from globalValues import NETWORK_SERVER_PAUSE
from globalValues import NETWORK_SERVER_STOP_TIMEOUT
from globalValues import NETWORK_SERVER_START_MARGIN
from globalValues import CLIENT_IDENTIFICATION_SUBJECT
from globalValues import CLIENT_ACCEPTED_SUBJECT
from globalValues import NETWORK_EVENT_SUBJECT
from globalValues import SENNA_HOST_SERVER
from globalValues import LOCAL_NETWORK_ADDRESS
from globalValues import NETWORK_WAIT_TIMEOUT
from globalValues import MAX_NETWORK_DATA_SIZE
from globalValues import MAX_MESSAGE_AGE
from globalValues import UNKNOWN_NETWORK_PORT
from globalValues import MONITOR_WAIT_INTERVAL
from globalValues import MAX_LOG_SIZE
from globalValues import BASIC_LOG_LEVEL
from classes.mainClass import *
from classes.events.event import Event
from classes.events.errors.error import Error
from classes.messages.message import Message
from classes.networks.serverClient import ServerClient
from classes.registries.classRegistry import ClassRegistry
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.networkTools.networkDiscoveryTool import NetworkDiscoveryTool
from classes.tools.networkTools.networkTool import NetworkTool
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.utils.files.logFiles.logFile import LogFile

"""basic values"""
BASIC_DESCRIPTION = "instance of network server"
BASIC_CLASS_DESCRIPTION = "class which receives the messages of the other programs and sends them messages and events"

class NetworkServer(MainClass):
    """
        class which receives the messages of the other programs and sends them messages and events:
        it works in the background, the program which starts it continues during this time

            life of a client (a program which connects to the server):
                it connects, then it has a few seconds for send a first message: this message gives its name to the server
                the server keeps the connection open: each side can send a message at any time
                the server can then send it a message (send_message) or an event (send_event), without waiting for a request

            a server visible from the network announces itself every few seconds: the clients can find it with its name only
            (see NetworkDiscoveryTool. A server on "127.0.0.1" is only for the programs of its computer: it is never announced)

            a received message is refused if:
                it is not encrypted and signed with the secret key of the server
                it is made for another program, or it does not come from the client of this connection
                it is too old, or it was signed before the start of the server
                it was already received

            example:
                class HomeServer(NetworkServer):
                    def on_message(self, message):
                        if message.messageSubject == "getTemperature":
                            self.send_message(message.messageSender, Message(messageSubject="temperature", messageContent={"value": 20.5}))

                server = HomeServer(networkServerName="homeAutomationSystem", networkServerAddress="0.0.0.0", readOnly=False)
                server.start(secretKey)
                server.send_event("kitchen", event)

            heritage:
                MainClass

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

                networkServerName: str
                networkServerAddress: str
                networkServerPort: int
                networkServerMaxClients: int
                logFilePath: str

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

                network server informations:
                    networkServerName: name of the server on the network, the clients write it in the messageRecipient of their messages (str)
                    networkServerAddress: address of this computer on which the port is opened, used at the next start (str ("127.0.0.1": only the programs of this computer, "0.0.0.0": all the computers of the network))
                    networkServerPort: port listened by the server, used at the next start (int (0: the computer chooses a free port))
                    networkServerMaxClients: maximum number of connections at the same time (int)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)

                network server work informations (never saved: a server loaded from a dict is not started):
                    networkServerIsRunning: allow to know if the server works in the background (bool) (readonly)
                    networkServerListenedPort: port really opened (int (UNKNOWN_NETWORK_PORT: the server is not started)) (readonly)
                    networkServerClientsNames: names of the connected clients, in alphabetical order (list(str)) (readonly)
                    networkServerClientsCount: number of connected clients (int) (readonly)
                    networkServerRegistry: registry given to start, it allows to build again the received events (ClassRegistry (None: the server was never started)) (readonly)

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

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    check_name_conformity: method used for check if a value can be the name of a program on the network (return: bool)
                    check_listened_port_conformity: method used for check if a value can be the port of a server, 0 is accepted (return: bool)
                    check_max_clients_conformity: method used for check if a value can be a maximum number of clients (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NetworkServer)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NetworkServer)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NetworkServer)

                check methods:
                    check_networkServerName_conformity: method used for check the conformity of the networkServerName attribute (return: bool)
                    check_networkServerAddress_conformity: method used for check the conformity of the networkServerAddress attribute (return: bool)
                    check_networkServerPort_conformity: method used for check the conformity of the networkServerPort attribute (return: bool)
                    check_networkServerMaxClients_conformity: method used for check the conformity of the networkServerMaxClients attribute (return: bool)
                    check_logFilePath_conformity: method used for check the conformity of the logFilePath attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                network server manipulation methods:
                    start: method used for open the port and start the server in the background (return: bool (False if it is not started))
                    stop: method used for close all the connections and stop the server (return: bool (True if the server is stopped))
                    wait: method used for wait for the end of the server (return: bool (True if the server is stopped))
                    join_threads: method used by stop and wait for wait for the end of one of the works in progress (return: None)

                send methods:
                    send_message: method used for send a message to a connected client (return: bool (True if it is sent))
                    send_message_to_all: method used for send a message to all the connected clients (return: list(str) (names of the clients to which it is sent))
                    send_event: method used for send an event or an error to a connected client (return: bool (True if it is sent))
                    send_event_to_all: method used for send an event or an error to all the connected clients (return: list(str) (names of the clients to which it is sent))
                    create_event_message: method used by send_event and send_event_to_all for put an event in a message (return: Message (None if it is refused))
                    is_client_connected: method used for know if a client is connected (return: bool)
                    get_client_connection: method used by send_message for get the connection of a client from its name (return: dict (None if the client is not connected))

                known clients methods (a client stays known after its disconnection, until the end of the program):
                    get_client: method used for get the informations of a known client from its name (return: ServerClient (None if the client is not known))
                    get_clients: method used for get the informations of all the known clients (return: list(ServerClient) (in alphabetical order))
                    forget_client: method used for forget a disconnected client (return: bool (False if the client is connected or not known))
                    register_client: method used by identify_client for note the connection of a client (return: bool (False if the connection is already ended))
                    update_client: method used for write in a known client what happened to its connection (return: bool)
                    build_client: method used by register_client for get the ServerClient of a new client, even if create_client fails (return: ServerClient)

                methods written again by the daughters and the mods:
                    on_message: method called for each accepted message (return: None)
                    on_event: method called for each event of the server (return: None)
                    create_client: method used for create the informations of a new client (return: ServerClient)
                    is_announced: method used for know if the server must be announced on the network (return: bool)
                    is_event_logged: method used for know if an event must be written in the log (return: bool)
                    get_event_classes: method used for get the classes of the events of the server (return: dict)
                    get_event_text: method used for get the text of an event written in the log (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str)

                background methods:
                    start_announcements: method used by start for announce the server on the network in the background (return: bool (False if it is not announced))
                    listen_connections: method executed in the background, it waits for the new clients until the stop (return: None)
                    accept_client: method used for keep a new connection and listen to it in the background (return: bool (False if it is refused))
                    listen_client: method executed in the background for each client, it receives its messages until the end of its connection (return: None)
                    end_client: method used for close the connection of a client and forget it (return: bool (False if it was already done))

                message methods:
                    receive_message: method used for check a received data, then give its message to on_message (return: bool (True if the message is accepted))
                    read_message: method used for decrypt the received data and build its message (return: Message (None if the data is not a message))
                    check_message: method used for know if a message must be refused (return: dict ({"operation": str ("" if the message is accepted), "message": Message, "subEvent": str}))
                    is_message_too_old: method used for know if a message is too old, or signed before the start of the server (return: bool)
                    remember_message: method used for keep the uuid of an accepted message (return: bool (False if it was already received))
                    identify_client: method used for give to a connection the name of its client (return: bool (False if the connection is ended))
                    process_message: method used for give an accepted message to on_message (return: bool (False if on_message failed))

                event methods:
                    emit_event: method used for write an event in the log, then give it to on_event (return: bool (False if on_event is not called or failed))
                    emit_network_server_event: method used for create an event about the server and emit it (return: bool)
                    emit_client_event: method used for create an event about a known client and emit it (return: bool)
                    emit_message_event: method used for create an event about a message and emit it (return: bool)

                log methods:
                    write_log: method used for write a message in the log of the server (return: bool)
                    get_log_file: method used for get the log of the server (return: LogFile (None if the server has no log))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (a locked server can not be started, stopped or modified, but if it is started it continues to receive and to send)
            (all the programs share the same secret key: a program which knows it can take the name of another one)
            (the messages are encrypted with the secret key: somebody who listens to the network only sees which computers talk together, when, and the size of the messages)
            (somebody who steals the secret key can read all the messages, also the old ones that he recorded: keep it in a protected file)
    """

    def __init__(self, networkServerName: str = "", networkServerAddress: str = LOCAL_NETWORK_ADDRESS, networkServerPort: int = NETWORK_SERVER_PORT, networkServerMaxClients: int = MAX_NETWORK_SERVER_CLIENTS, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "NetworkServer", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NetworkServer", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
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

            if networkServerName == "" or self.check_name_conformity(networkServerName):
                if NetworkTool.check_address_conformity(networkServerAddress):
                    if self.check_listened_port_conformity(networkServerPort):
                        if self.check_max_clients_conformity(networkServerMaxClients):
                            if self.check_attribute_type_conformity(logFilePath, str):
                                self._networkServerName = networkServerName
                                self._networkServerAddress = networkServerAddress
                                self._networkServerPort = networkServerPort
                                self._networkServerMaxClients = networkServerMaxClients
                                self._logFilePath = logFilePath

                                # work of the server: never saved
                                self._networkServerListenedPort = UNKNOWN_NETWORK_PORT
                                self._networkServerRegistry = None
                                self._secretKey = ""
                                self._startTime = 0.0

                                # connections: a dict for each client, see accept_client
                                self._clients = []

                                # informations of the clients already seen, connected or not: {name: ServerClient}
                                self._knownClients = {}

                                # lock of the known clients: _clientsLock can be taken inside it, never the opposite
                                self._knownClientsLock = threading.RLock()

                                # messages accepted a short time ago: {uuid: datetime of the message}
                                self._receivedMessages = {}

                                # threads: works done by the program at the same time as the first one, one for the port and one for each client
                                self._threads = []

                                # request read by the threads: they end when it is set
                                self._stopRequest = threading.Event()

                                # lock of the lists above: it is kept a very short time, never during a sending or a call of on_message or on_event
                                self._clientsLock = threading.Lock()

                                # lock of on_message and on_event: they are called one after the other, never at the same time
                                self._callLock = threading.RLock()
                                self._callThread = None
                                self._eventInProgress = False
                            else:
                                raise TypeError("logFilePath must be str")
                        else:
                            raise TypeError("networkServerMaxClients must be a number, 1 or more")
                    else:
                        raise TypeError("networkServerPort must be a number from 0 to 65535")
                else:
                    raise TypeError("networkServerAddress must be an ip address")
            else:
                raise TypeError("networkServerName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a program on the network: a text of 1 to 100 visible characters
            (the names are written in the logs: a line break would allow to write a false line)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if 0 < len(name) <= MAX_NETWORK_NAME_LENGTH and name.isprintable() and name.strip() == name:
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_listened_port_conformity(port):
        """
            method used for check if a value can be the port of a server: a number from 1 to 65535, or 0 for let the computer choose a free port
            (True and False are refused: python takes them for 1 and 0)

                return:
                    bool
        """
        portIsConform = NetworkTool.check_port_conformity(port)

        if MainClass.check_attribute_type_conformity(port, int) and MainClass.check_attribute_type_conformity(port, bool) == False:
            if port == 0:
                portIsConform = True

        return portIsConform

    @staticmethod
    def check_max_clients_conformity(maxClients):
        """
            method used for check if a value can be a maximum number of clients: a number, 1 or more
            (True is refused: python takes it for 1)

                return:
                    bool
        """
        maxClientsIsConform = False

        if MainClass.check_attribute_type_conformity(maxClients, int) and MainClass.check_attribute_type_conformity(maxClients, bool) == False:
            if maxClients >= 1:
                maxClientsIsConform = True

        return maxClientsIsConform

    ###Properties###
    @property
    def networkServerName(self):
        return self._networkServerName

    @networkServerName.setter
    def networkServerName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._networkServerName = value
                self.update_update_informations()
            else:
                raise TypeError("networkServerName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def networkServerAddress(self):
        return self._networkServerAddress

    @networkServerAddress.setter
    def networkServerAddress(self, value):
        if self.readOnly == False:
            if NetworkTool.check_address_conformity(value):
                self._networkServerAddress = value
                self.update_update_informations()
            else:
                raise TypeError("networkServerAddress must be an ip address")
        else:
            raise PermissionError("readOnly class")

    @property
    def networkServerPort(self):
        return self._networkServerPort

    @networkServerPort.setter
    def networkServerPort(self, value):
        if self.readOnly == False:
            if self.check_listened_port_conformity(value):
                self._networkServerPort = value
                self.update_update_informations()
            else:
                raise TypeError("networkServerPort must be a number from 0 to 65535")
        else:
            raise PermissionError("readOnly class")

    @property
    def networkServerMaxClients(self):
        return self._networkServerMaxClients

    @networkServerMaxClients.setter
    def networkServerMaxClients(self, value):
        if self.readOnly == False:
            if self.check_max_clients_conformity(value):
                self._networkServerMaxClients = value
                self.update_update_informations()
            else:
                raise TypeError("networkServerMaxClients must be a number, 1 or more")
        else:
            raise PermissionError("readOnly class")

    @property
    def logFilePath(self):
        return self._logFilePath

    @logFilePath.setter
    def logFilePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._logFilePath = value
                self.update_update_informations()
            else:
                raise TypeError("logFilePath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def networkServerIsRunning(self):
        with self._clientsLock:
            isRunning = any(thread.is_alive() for thread in self._threads)

        return isRunning

    @networkServerIsRunning.setter
    def networkServerIsRunning(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def networkServerListenedPort(self):
        listenedPort = UNKNOWN_NETWORK_PORT

        if self.networkServerIsRunning:
            listenedPort = self._networkServerListenedPort

        return listenedPort

    @networkServerListenedPort.setter
    def networkServerListenedPort(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def networkServerClientsNames(self):
        # a client without name is not accepted yet
        with self._clientsLock:
            names = [client["name"] for client in self._clients if client["name"] != ""]

        return sorted(names)

    @networkServerClientsNames.setter
    def networkServerClientsNames(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def networkServerClientsCount(self):
        return len(self.networkServerClientsNames)

    @networkServerClientsCount.setter
    def networkServerClientsCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def networkServerRegistry(self):
        return self._networkServerRegistry

    @networkServerRegistry.setter
    def networkServerRegistry(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_networkServerName_conformity(self):
        """
            method used for check the networkServerName attribute conformity

                return:
                    bool
        """
        networkServerNameIsConform = False

        if self.networkServerName == "" or self.check_name_conformity(self.networkServerName):
            networkServerNameIsConform = True

        return networkServerNameIsConform

    def check_networkServerAddress_conformity(self):
        """
            method used for check the networkServerAddress attribute conformity

                return:
                    bool
        """
        networkServerAddressIsConform = False

        if NetworkTool.check_address_conformity(self.networkServerAddress):
            networkServerAddressIsConform = True

        return networkServerAddressIsConform

    def check_networkServerPort_conformity(self):
        """
            method used for check the networkServerPort attribute conformity

                return:
                    bool
        """
        networkServerPortIsConform = False

        if self.check_listened_port_conformity(self.networkServerPort):
            networkServerPortIsConform = True

        return networkServerPortIsConform

    def check_networkServerMaxClients_conformity(self):
        """
            method used for check the networkServerMaxClients attribute conformity

                return:
                    bool
        """
        networkServerMaxClientsIsConform = False

        if self.check_max_clients_conformity(self.networkServerMaxClients):
            networkServerMaxClientsIsConform = True

        return networkServerMaxClientsIsConform

    def check_logFilePath_conformity(self):
        """
            method used for check the logFilePath attribute conformity

                return:
                    bool
        """
        logFilePathIsConform = False

        if self.check_attribute_type_conformity(self.logFilePath, str):
            logFilePathIsConform = True

        return logFilePathIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_networkServerName_conformity() and self.check_networkServerAddress_conformity()
                    and self.check_networkServerPort_conformity() and self.check_networkServerMaxClients_conformity()
                    and self.check_logFilePath_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """network server manipulation methods"""
    def start(self, secretKey: str, registry: ClassRegistry = None):
        """
            method used for open the port and start the server in the background
                - secretKey: key shared by all the programs, see Message.create_secret_key. It is never saved with the server
                - registry: registry which knows the classes of the mods, None for only use the classes of the core
            (the server ends with the program: use wait at the end of a program which only has its server to do)

                return:
                    bool (False if the server is locked, already started, or if it can not start: the reason is in the event)
        """
        success = False

        # the first client waits for the end of the method: "started" is always the first event
        with self._callLock:
            if self.readOnly == False and self.networkServerIsRunning == False:
                failure = ""

                if self.networkServerName == "":
                    failure = "server without name"

                elif Message.check_secret_key_conformity(secretKey) == False:
                    failure = "secret key not conform"

                elif registry is not None and self.check_attribute_type_conformity(registry, ClassRegistry) == False:
                    failure = "registry not conform"

                else:
                    listener = NetworkTool.start_listening(self.networkServerPort, self.networkServerAddress)

                    if listener is None:
                        failure = "port not opened"
                    else:
                        self._secretKey = secretKey
                        self._networkServerListenedPort = NetworkTool.get_local_port(listener)

                        if registry is None:
                            self._networkServerRegistry = ClassRegistry()
                        else:
                            self._networkServerRegistry = registry

                        # monotonic: clock which never goes back, even if the hour of the computer is changed
                        self._startTime = time.monotonic()

                        # a new request for each start: the old one asked the end
                        self._stopRequest = threading.Event()

                        try:
                            # daemon: the program can end without waiting for the server
                            listenThread = threading.Thread(target=self.listen_connections, args=(listener, self._stopRequest), daemon=True)

                            # the lock is taken before: the thread of the first client is always added after this one
                            with self._clientsLock:
                                listenThread.start()
                                self._threads = [listenThread]
                        except Exception as error:
                            NetworkTool.close_connection(listener)
                            self._secretKey = ""
                            failure = type(error).__name__

                if failure == "":
                    success = True
                    self.start_announcements(self._stopRequest)
                    self.emit_network_server_event("started")
                else:
                    self.emit_network_server_event("failedStart", failure)

        return success

    def stop(self, timeout: float = NETWORK_SERVER_STOP_TIMEOUT):
        """
            method used for stop the server: the port and all the connections are closed, the on_message in progress is finished before
            (timeout: maximum duration in seconds given to the works in progress)

                return:
                    bool (True if the server is stopped, False if it is locked, not started, or if a work in progress is too long)
        """
        success = False

        if self.readOnly == False and self.networkServerIsRunning and NetworkTool.check_timeout_conformity(timeout):
            # listen_connections sees the request, then it closes the port and the connections
            self._stopRequest.set()

            # called by on_message or on_event: the server can not wait for its own end, it ends just after them
            if self._callThread is threading.current_thread():
                success = True
            else:
                limit = time.monotonic() + timeout

                while self.networkServerIsRunning and time.monotonic() < limit:
                    self.join_threads(min(MONITOR_WAIT_INTERVAL, max(0, limit - time.monotonic())))

                success = self.networkServerIsRunning == False

                if success:
                    # nobody needs the key anymore
                    self._secretKey = ""

            if success:
                self.emit_network_server_event("stopped")
            else:
                # the request stays: the server ends after its works in progress
                self.emit_network_server_event("failedStop")

        return success

    def wait(self, timeout: float = None):
        """
            method used for wait for the end of the server: the program does nothing else during this time
            (timeout: maximum duration in seconds, None for wait without limit)

                return:
                    bool (True if the server is stopped)
        """
        if timeout is None or NetworkTool.check_timeout_conformity(timeout):
            limit = None

            if timeout is not None:
                limit = time.monotonic() + timeout

            while (self.networkServerIsRunning and self._callThread is not threading.current_thread()
                   and (limit is None or time.monotonic() < limit)):
                duration = MONITOR_WAIT_INTERVAL

                if limit is not None:
                    duration = max(0, min(duration, limit - time.monotonic()))

                self.join_threads(duration)

        return self.networkServerIsRunning == False

    def join_threads(self, duration: float):
        """
            method used by stop and wait for wait for the end of one of the works in progress
            (duration: maximum duration in seconds)

                return:
                    None
        """
        with self._clientsLock:
            threads = [thread for thread in self._threads if thread.is_alive()]

        if threads != []:
            threads[0].join(duration)

    """send methods"""
    def send_message(self, clientName: str, message: Message):
        """
            method used for send a message to a connected client
                - the server sends a copy: it writes the sender, the recipient and the signature on it, the message given does not change
                - the same message can then be sent to several clients, and a received message can be sent to another client
                - True does not mean that the client has read the message: it must answer for confirm it
                - a client which does not answer anymore can block the method during a few seconds

                example:
                    server.send_message("kitchen", Message(messageSubject="setLight", messageContent={"light": "on"}))

                return:
                    bool (True if the message is sent)
        """
        success = False
        failure = ""
        sentMessage = None

        if self.check_attribute_type_conformity(message, Message) and self.check_attribute_type_conformity(clientName, str):
            try:
                sentMessage = message.clone(readOnly=False)

                if sentMessage == False:
                    sentMessage = None
                    failure = "message not conform"
                else:
                    sentMessage.messageSender = self.networkServerName
                    sentMessage.messageRecipient = clientName
                    client = self.get_client_connection(clientName)

                    if client is None:
                        failure = "client not connected"

                    elif sentMessage.sign(self._secretKey) == False:
                        failure = "message not signed"

                    else:
                        data = EncryptionTool.encrypt_data(sentMessage.to_bytes(), self._secretKey)

                        if data == b"":
                            failure = "message not encrypted"

                        elif len(data) > MAX_NETWORK_DATA_SIZE:
                            failure = "message too big"
                        else:
                            # only one sending at the same time on a connection: two mixed messages could not be read
                            with client["sendLock"]:
                                success = NetworkTool.send_data(client["connection"], data)

                            if success == False:
                                failure = "connection lost"

            except Exception as error:
                success = False
                failure = type(error).__name__

            if success:
                self.emit_message_event("sent", sentMessage)
            else:
                self.emit_message_event("failedSend", sentMessage, failure)

        return success

    def send_message_to_all(self, message: Message):
        """
            method used for send a message to all the connected clients, one after the other

                return:
                    list(str) (names of the clients to which the message is sent)
        """
        clientsNames = []

        for clientName in self.networkServerClientsNames:
            if self.send_message(clientName, message):
                clientsNames.append(clientName)

        return clientsNames

    def send_event(self, clientName: str, event: Event):
        """
            method used for send an event or an error to a connected client, at any time: a routine, an alert...
            (the client builds it again with message.create_content_instance(registry, Event), the event of a mod must be in the two registries)

                example:
                    server.send_event("kitchen", Event(event="routine", subEvent="good night"))

                return:
                    bool (True if the event is sent)
        """
        success = False
        message = self.create_event_message(event)

        if message is not None:
            success = self.send_message(clientName, message)

        return success

    def send_event_to_all(self, event: Event):
        """
            method used for send an event or an error to all the connected clients, one after the other

                return:
                    list(str) (names of the clients to which the event is sent)
        """
        clientsNames = []
        message = self.create_event_message(event)

        if message is not None:
            clientsNames = self.send_message_to_all(message)

        return clientsNames

    def create_event_message(self, event: Event):
        """
            method used by send_event and send_event_to_all for put an event in a message

                return:
                    Message (None if the server was never started, if the event is not conform, or if its class is not in the registry)
        """
        message = None

        if self.check_attribute_type_conformity(event, Event) and self.networkServerRegistry is not None:
            newMessage = Message(messageSender=self.networkServerName, messageSubject=NETWORK_EVENT_SUBJECT, readOnly=False)

            try:
                if newMessage.set_content_from_instance(event, self.networkServerRegistry):
                    message = newMessage
            except Exception as error:
                message = None

            if message is None:
                self.emit_message_event("failedSend", newMessage, "event not conform or not in the registry")

        return message

    def is_client_connected(self, clientName: str):
        """
            method used for know if a client is connected
            (a network cable which is unplugged is only noticed after about one minute)

                return:
                    bool
        """
        return clientName in self.networkServerClientsNames

    def get_client_connection(self, clientName: str):
        """
            method used by send_message for get the connection of a client from its name

                return:
                    dict (None if the client is not connected)
        """
        foundClient = None

        if clientName != "":
            with self._clientsLock:
                for client in self._clients:
                    if client["name"] == clientName:
                        foundClient = client

        return foundClient

    """known clients methods"""
    def get_client(self, clientName: str):
        """
            method used for get the informations of a known client from its name, even if it is disconnected
            (it is the class kept by the server, not a copy: the program can complete its description, its tags, its extraData...)

                example:
                    client = server.get_client("kitchen")

                return:
                    ServerClient (None if the client never came since the creation of the server)
        """
        foundClient = None

        if self.check_attribute_type_conformity(clientName, str):
            with self._knownClientsLock:
                foundClient = self._knownClients.get(clientName)

        return foundClient

    def get_clients(self):
        """
            method used for get the informations of all the known clients, connected or not

                return:
                    list(ServerClient) (in alphabetical order)
        """
        with self._knownClientsLock:
            clients = [self._knownClients[clientName] for clientName in sorted(self._knownClients.keys())]

        return clients

    def forget_client(self, clientName: str):
        """
            method used for forget a disconnected client (example: a Raspberry Pi which is not used anymore)
            (it is not a ban: if the client comes back, it is known again)

                return:
                    bool (False if the server is locked, if the client is connected or not known)
        """
        success = False

        if self.readOnly == False:
            with self._knownClientsLock:
                if self.get_client(clientName) is not None and self.is_client_connected(clientName) == False:
                    del self._knownClients[clientName]
                    success = True

        return success

    def register_client(self, client: dict):
        """
            method used by identify_client for note the connection of a client, it becomes known if it is its first one

                return:
                    bool (False if the connection is already ended or replaced)
        """
        success = False
        serverClient = self.get_client(client["name"])

        # built before the lock: create_client can be written by a mod, it can use the server
        if serverClient is None:
            serverClient = self.build_client(client["name"])

        with self._knownClientsLock:
            serverClient = self._knownClients.setdefault(client["name"], serverClient)

            # a newer connection writes its own informations
            if self.get_client_connection(client["name"]) is client:
                success = self.update_client(client["name"], "connected", NetworkTool.get_remote_address(client["connection"]))

        return success

    def update_client(self, clientName: str, operation: str, address: str = ""):
        """
            method used for write in a known client what happened to its connection
            (operation: "connected", "disconnected" or "messageReceived". An error in the ServerClient of a mod never stops the server)

                return:
                    bool (False if the client is not known, if it is locked, or if its class failed)
        """
        success = False
        failure = ""
        serverClient = self.get_client(clientName)

        if serverClient is not None:
            with self._knownClientsLock:
                try:
                    if operation == "connected":
                        success = serverClient.set_connected(address)

                    elif operation == "messageReceived":
                        success = serverClient.set_message_received()

                    # the client can already be connected again
                    elif self.is_client_connected(clientName) == False:
                        success = serverClient.set_disconnected()

                except Exception as error:
                    failure = type(error).__name__

            if failure != "":
                self.emit_client_event("failedUpdateClient", clientName, failure)

        return success

    def build_client(self, clientName: str):
        """
            method used by register_client for get the ServerClient of a new client
            (an error in the create_client of a mod never refuses a client: it receives a basic ServerClient)

                return:
                    ServerClient
        """
        serverClient = None
        failure = ""

        try:
            serverClient = self.create_client(clientName)

            if self.check_attribute_type_conformity(serverClient, ServerClient) == False or serverClient.serverClientName != clientName:
                serverClient = None
                failure = "client created not conform"
        except Exception as error:
            failure = type(error).__name__

        if serverClient is None:
            serverClient = ServerClient(serverClientName=clientName, readOnly=False)
            self.emit_client_event("failedCreateClient", clientName, failure)

        return serverClient

    """methods written again by the daughters and the mods"""
    def create_client(self, clientName: str):
        """
            method used for create the informations of a new client: written again for use a daughter of ServerClient
            (the class must not be locked: the server writes in it the connections and the messages of the client)

                example:
                    class HomeServer(NetworkServer):
                        def create_client(self, clientName):
                            return RoomClient(serverClientName=clientName, readOnly=False)

                return:
                    ServerClient
        """
        return ServerClient(serverClientName=clientName, readOnly=False)

    def on_message(self, message: Message):
        """
            method called for each accepted message: written again for react to them (answer, send the message to another client...)
                - messageSender gives the name of the client
                - the messages are given one after the other: a long work delays the next ones

                example:
                    class MyServer(NetworkServer):
                        def on_message(self, message):
                            event = message.create_content_instance(self.networkServerRegistry, Event)

                            if isinstance(event, RamAlmostFull):
                                self.send_event_to_all(event)

                return:
                    None
        """
        pass

    def on_event(self, event: Event):
        """
            method called for each event and each error of the server: written again for react to them (a client connects, a message is refused...)
            (an event created by the work of on_event is not given to on_event: they would follow each other without end)

                example:
                    class MyServer(NetworkServer):
                        def on_event(self, event):
                            if isinstance(event, NetworkServerClientDisconnected):
                                print(event.networkServerClientName)

                return:
                    None
        """
        pass

    def is_announced(self):
        """
            method used for know if the server must be announced on the network
            (written again by a mod which wants a discreet server: its clients then need its address)

                return:
                    bool (False if the server only listens to its own computer)
        """
        return NetworkDiscoveryTool.is_local_address(self.networkServerAddress) == False

    def is_event_logged(self, event: Event):
        """
            method used for know if an event must be written in the log
            (the messages sent and received without problem are not written: they are numerous, and the memory card of a Raspberry Pi wears out)

                return:
                    bool
        """
        eventClasses = self.get_event_classes()

        return type(event) not in (eventClasses["sent"], eventClasses["received"])

    def get_event_classes(self):
        """
            method used for get the classes of the events of the server: written again by a server which has its own events
            (imported here and not at the beginning of the file: these events import the class NetworkServer)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.networkServerEvents.networkServerOperationEvents.networkServerStarted import NetworkServerStarted
        from classes.events.networkServerEvents.networkServerOperationEvents.networkServerStopped import NetworkServerStopped
        from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientConnected import NetworkServerClientConnected
        from classes.events.networkServerEvents.networkServerOperationEvents.networkServerClientDisconnected import NetworkServerClientDisconnected
        from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedStartNetworkServer import FailedStartNetworkServer
        from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedStopNetworkServer import FailedStopNetworkServer
        from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedAcceptNetworkServerClient import FailedAcceptNetworkServerClient
        from classes.events.errors.networkServerErrors.networkServerOperationErrors.failedProcessNetworkServerMessage import FailedProcessNetworkServerMessage
        from classes.events.errors.networkServerErrors.networkServerOperationErrors.networkServerClientRefused import NetworkServerClientRefused
        from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedCreateServerClient import FailedCreateServerClient
        from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedUpdateServerClient import FailedUpdateServerClient
        from classes.events.messageEvents.messageOperationEvents.messageSent import MessageSent
        from classes.events.messageEvents.messageOperationEvents.messageReceived import MessageReceived
        from classes.events.errors.messageErrors.messageOperationErrors.failedSendMessage import FailedSendMessage
        from classes.events.errors.messageErrors.messageOperationErrors.failedReceiveMessage import FailedReceiveMessage
        from classes.events.errors.messageErrors.messageOperationErrors.invalidMessageSignature import InvalidMessageSignature
        from classes.events.errors.messageErrors.messageOperationErrors.messageRefused import MessageRefused
        from classes.events.errors.messageErrors.messageOperationErrors.messageTooOld import MessageTooOld
        from classes.events.errors.messageErrors.messageOperationErrors.messageAlreadyReceived import MessageAlreadyReceived

        return {
            "started": NetworkServerStarted,
            "stopped": NetworkServerStopped,
            "connected": NetworkServerClientConnected,
            "disconnected": NetworkServerClientDisconnected,
            "failedStart": FailedStartNetworkServer,
            "failedStop": FailedStopNetworkServer,
            "failedAccept": FailedAcceptNetworkServerClient,
            "failedProcess": FailedProcessNetworkServerMessage,
            "clientRefused": NetworkServerClientRefused,
            "failedCreateClient": FailedCreateServerClient,
            "failedUpdateClient": FailedUpdateServerClient,
            "sent": MessageSent,
            "received": MessageReceived,
            "failedSend": FailedSendMessage,
            "failedReceive": FailedReceiveMessage,
            "invalidSignature": InvalidMessageSignature,
            "messageRefused": MessageRefused,
            "tooOld": MessageTooOld,
            "alreadyReceived": MessageAlreadyReceived
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log

                example:
                    "network server client connected: kitchen"

                return:
                    str
        """
        text = event.event
        clientName = getattr(event, "networkServerClientName", getattr(event, "targetServerClientName", ""))

        if clientName != "":
            text = f"{text}: {clientName}"

        if event.subEvent != "":
            text = f"{text}: {event.subEvent}"

        return text

    def get_event_log_level(self, event: Event):
        """
            method used for get the level of an event in the log

                return:
                    str (see LOG_LEVELS)
        """
        level = BASIC_LOG_LEVEL

        if self.check_attribute_type_conformity(event, Error):
            level = "ERROR"

        return level

    """background methods"""
    def start_announcements(self, stopRequest: threading.Event):
        """
            method used by start for announce the server on the network in the background, until its stop
            (a server which can not be announced works normally: only its clients without address can not find it)

                return:
                    bool (False if the server is not announced)
        """
        success = False

        try:
            if self.is_announced():
                announcement = (self.networkServerName, SENNA_HOST_SERVER, self._networkServerListenedPort, self._secretKey, self.networkServerAddress, stopRequest)
                announcementThread = threading.Thread(target=NetworkDiscoveryTool.repeat_announcements, args=announcement, daemon=True)

                with self._clientsLock:
                    announcementThread.start()
                    self._threads.append(announcementThread)

                success = True
        except Exception as error:
            self.write_log(f"network server not announced: {type(error).__name__}", "ERROR")

        return success

    def listen_connections(self, listener: socket.socket, stopRequest: threading.Event):
        """
            method executed in the background by start: it waits for the new clients until the stop, then it closes the port and all the connections
            (an error never stops the server: the next client is accepted)

                return:
                    None
        """
        while stopRequest.is_set() == False:
            try:
                connection = NetworkTool.accept_connection(listener, NETWORK_SERVER_LISTEN_INTERVAL)

                if connection is None:
                    # the wait can end immediately if the computer has a problem: without pause, the processor would be overloaded
                    stopRequest.wait(NETWORK_SERVER_PAUSE)
                else:
                    self.accept_client(connection, stopRequest)

            except Exception as error:
                self.emit_network_server_event("failedAccept", type(error).__name__)

        NetworkTool.close_connection(listener)

        with self._clientsLock:
            clients = list(self._clients)

        # listen_client sees the end of its connection, then it ends its client
        for client in clients:
            NetworkTool.close_connection(client["connection"])

    def accept_client(self, connection: socket.socket, stopRequest: threading.Event):
        """
            method used for keep a new connection and listen to it in the background
            (the client has no name yet: its first message gives it)

                return:
                    bool (False if the connection is refused)
        """
        success = False
        client = {
            "connection": connection,
            "name": "",
            "sendLock": threading.Lock(),
            "identificationLimit": time.monotonic() + NETWORK_IDENTIFICATION_TIMEOUT
        }

        with self._clientsLock:
            # the threads of the old clients are forgotten
            self._threads = [thread for thread in self._threads if thread.is_alive()]

            if len(self._clients) < self.networkServerMaxClients:
                self._clients.append(client)
                success = True

        if success:
            try:
                clientThread = threading.Thread(target=self.listen_client, args=(client, stopRequest), daemon=True)

                with self._clientsLock:
                    clientThread.start()
                    self._threads.append(clientThread)

            except Exception as error:
                success = False
                self.end_client(client)
                self.emit_network_server_event("failedAccept", type(error).__name__)
        else:
            NetworkTool.close_connection(connection)
            self.emit_network_server_event("clientRefused", "too many clients")

        return success

    def listen_client(self, client: dict, stopRequest: threading.Event):
        """
            method executed in the background for each client: it receives its messages until the end of its connection
            (a client which does not send a good first message quickly is refused)

                return:
                    None
        """
        connection = client["connection"]

        try:
            while stopRequest.is_set() == False and NetworkTool.check_connection_conformity(connection):
                timeout = NETWORK_WAIT_TIMEOUT

                if client["name"] == "":
                    timeout = max(NETWORK_SERVER_PAUSE, client["identificationLimit"] - time.monotonic())

                data = NetworkTool.receive_data(connection, timeout)

                if data is None:
                    # nothing received: the client is silent, or its connection is lost
                    if NetworkTool.is_connection_alive(connection) == False:
                        NetworkTool.close_connection(connection)

                # an empty data only says "i am still there"
                elif data != b"" and stopRequest.is_set() == False:
                    messageIsAccepted = self.receive_message(client, data)

                    # a program without name has no second chance: it can not try thousands of signatures
                    if messageIsAccepted == False and client["name"] == "":
                        NetworkTool.close_connection(connection)

                if client["name"] == "" and time.monotonic() >= client["identificationLimit"]:
                    if stopRequest.is_set() == False and NetworkTool.check_connection_conformity(connection):
                        NetworkTool.close_connection(connection)
                        self.emit_network_server_event("clientRefused", "no identification")

        except Exception as error:
            self.emit_message_event("failedReceive", None, type(error).__name__)

        finally:
            self.end_client(client)

    def end_client(self, client: dict):
        """
            method used for close the connection of a client and forget it
            (it can be called several times: the event is only emitted the first time)

                return:
                    bool (False if it was already done)
        """
        success = False

        with self._clientsLock:
            # "is": the same connection, not another one which looks like it
            for knownClient in list(self._clients):
                if knownClient is client:
                    self._clients.remove(client)
                    success = True

        NetworkTool.close_connection(client["connection"])

        if success and client["name"] != "":
            self.update_client(client["name"], "disconnected")
            self.emit_network_server_event("disconnected", clientName=client["name"])

        return success

    """message methods"""
    def receive_message(self, client: dict, data: bytes):
        """
            method used for check a received data, then give its message to on_message

                return:
                    bool (True if the message is accepted)
        """
        success = False
        message = self.read_message(data)
        refusal = self.check_message(client, message)

        if refusal["operation"] == "":
            if self.identify_client(client, message.messageSender):
                success = True
                self.update_client(message.messageSender, "messageReceived")
                self.emit_message_event("received", message)

                if message.messageSubject == CLIENT_IDENTIFICATION_SUBJECT:
                    # the client knows that its name and its key are good
                    self.send_message(message.messageSender, Message(messageSubject=CLIENT_ACCEPTED_SUBJECT))
                else:
                    self.process_message(message)
        else:
            self.emit_message_event(refusal["operation"], refusal["message"], refusal["subEvent"])

        return success

    def read_message(self, data: bytes):
        """
            method used for decrypt the received data and build its message

                return:
                    Message (None if the data can not be decrypted or is not a message)
        """
        message = None

        try:
            decryptedData = EncryptionTool.decrypt_data(data, self._secretKey)

            # None: data not encrypted, encrypted with another secret key, or modified
            if decryptedData is not None:
                newMessage = Message.__init_from_bytes__(decryptedData)

                if self.check_attribute_type_conformity(newMessage, Message):
                    message = newMessage
        except Exception as error:
            message = None

        return message

    def check_message(self, client: dict, message: Message):
        """
            method used for know if a message must be refused, an accepted message is remembered
                - operation: key of get_event_classes ("" if the message is accepted)
                - message: message which can be written in the event, None if nobody knows who wrote it
                - subEvent: reason of the refusal

                return:
                    dict ({"operation": str, "message": Message, "subEvent": str})
        """
        refusal = {"operation": "", "message": message, "subEvent": ""}

        if message is None:
            refusal["operation"] = "failedReceive"
            refusal["subEvent"] = "data not conform or other secret key"

        elif message.check_signature(self._secretKey) == False:
            # without a good signature, all the message can be false: its informations are not used
            refusal["operation"] = "invalidSignature"
            refusal["message"] = None
            refusal["subEvent"] = client["name"]

        elif message.messageRecipient != self.networkServerName:
            refusal["operation"] = "messageRefused"
            refusal["subEvent"] = "message for another program"

        elif self.check_name_conformity(message.messageSender) == False or message.messageSender == self.networkServerName:
            refusal["operation"] = "messageRefused"
            refusal["subEvent"] = "name of the sender not conform"

        elif client["name"] != "" and message.messageSender != client["name"]:
            refusal["operation"] = "messageRefused"
            refusal["subEvent"] = "message of another client"

        elif self.is_message_too_old(message):
            refusal["operation"] = "tooOld"

        elif self.remember_message(message) == False:
            refusal["operation"] = "alreadyReceived"

        return refusal

    def is_message_too_old(self, message: Message):
        """
            method used for know if a message is too old
            (a message signed before the start is refused: the server does not know anymore if it was already received)

                return:
                    bool
        """
        messageIsTooOld = True

        if message.is_recent(MAX_MESSAGE_AGE) and message.isExpired == False:
            age = (datetime.now(timezone.utc) - message.messageDatetime).total_seconds()
            workDuration = time.monotonic() - self._startTime

            if age <= workDuration + NETWORK_SERVER_START_MARGIN:
                messageIsTooOld = False

        return messageIsTooOld

    def remember_message(self, message: Message):
        """
            method used for keep the uuid of an accepted message: somebody could copy it on the network and send it again
            (the old ones are forgotten: they would be refused because of their age)

                return:
                    bool (False if the message was already received)
        """
        success = False
        now = datetime.now(timezone.utc)

        with self._clientsLock:
            for messageUuid in list(self._receivedMessages.keys()):
                if (now - self._receivedMessages[messageUuid]).total_seconds() > MAX_MESSAGE_AGE:
                    del self._receivedMessages[messageUuid]

            if message.uuid not in self._receivedMessages:
                self._receivedMessages[message.uuid] = message.messageDatetime
                success = True

        return success

    def identify_client(self, client: dict, clientName: str):
        """
            method used for give to a connection the name of its client, with its first message
            (if this name is already connected, the old connection is closed: a computer which restarts does not close its old one)

                return:
                    bool (False if the connection is ended)
        """
        success = False
        isNewClient = False
        oldClient = None

        with self._clientsLock:
            if any(knownClient is client for knownClient in self._clients):
                success = True

                if client["name"] == "":
                    isNewClient = True

                    for knownClient in list(self._clients):
                        if knownClient["name"] == clientName:
                            oldClient = knownClient

                    if oldClient is not None:
                        self._clients.remove(oldClient)

                    client["name"] = clientName

        # before the events: on_event can already use get_client
        if isNewClient:
            self.register_client(client)

        if oldClient is not None:
            NetworkTool.close_connection(oldClient["connection"])
            self.emit_network_server_event("disconnected", "replaced by a new connection", clientName)

        if isNewClient:
            self.emit_network_server_event("connected", clientName=clientName)

        return success

    def process_message(self, message: Message):
        """
            method used for give an accepted message to on_message
            (an error in the on_message of a mod never stops the server: it is given to on_event)

                return:
                    bool (False if on_message failed)
        """
        success = False

        with self._callLock:
            previousThread = self._callThread
            self._callThread = threading.current_thread()

            try:
                self.on_message(message)
                success = True
            except Exception as error:
                # the text of the error can contain a secret: only its name is given
                self.emit_network_server_event("failedProcess", type(error).__name__, message.messageSender)

            self._callThread = previousThread

        return success

    """event methods"""
    def emit_event(self, event: Event):
        """
            method used for write an event in the log, then give it to on_event
                - an error in the on_event of a mod never stops the server: it is only written in the log
                - an event created by the work of on_event is only written in the log: on_event would call itself without end

                return:
                    bool (False if on_event is not called or failed)
        """
        success = False

        with self._callLock:
            if self.is_event_logged(event):
                self.write_log(self.get_event_text(event), self.get_event_log_level(event))

            if self._eventInProgress == False:
                previousThread = self._callThread
                self._callThread = threading.current_thread()
                self._eventInProgress = True

                try:
                    self.on_event(event)
                    success = True
                except Exception as error:
                    self.write_log(f"on_event failed: {type(error).__name__}", "ERROR")

                self._eventInProgress = False
                self._callThread = previousThread

        return success

    def emit_network_server_event(self, operation: str, subEvent: str = "", clientName: str = ""):
        """
            method used for create an event about the server and emit it
            (operation: key of get_event_classes, example: "started")

                return:
                    bool
        """
        event = self.get_event_classes()[operation](networkServerClientName=clientName, subEvent=subEvent, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_networkServer(self)

        return self.emit_event(event)

    def emit_client_event(self, operation: str, clientName: str, subEvent: str = ""):
        """
            method used for create an event about a known client and emit it
            (operation: key of get_event_classes, example: "failedCreateClient")

                return:
                    bool
        """
        event = self.get_event_classes()[operation](targetServerClientName=clientName, targetServerClientIsConnected=self.is_client_connected(clientName), subEvent=subEvent, sourceName=self.sourceName, readOnly=False)

        return self.emit_event(event)

    def emit_message_event(self, operation: str, message: Message = None, subEvent: str = ""):
        """
            method used for create an event about a message and emit it
            (operation: key of get_event_classes, example: "received". message: None if the message is not known)

                return:
                    bool
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False)

        if message is not None:
            event.set_target_from_message(message)

        return self.emit_event(event)

    """log methods"""
    def write_log(self, message: str, level: str = BASIC_LOG_LEVEL):
        """
            method used for write a message in the log of the server
            (the folder of the log is created if it does not exist, and a log too big becomes an archive)

                return:
                    bool (False if the server has no log, or if the log can not be written)
        """
        success = False

        if self.logFilePath != "":
            with self._callLock:
                sourceName = self.networkServerName

                if sourceName == "":
                    sourceName = self.className

                if LogFileTool.is_log_rotation_needed(self.logFilePath, MAX_LOG_SIZE):
                    LogFileTool.rotate_log_file(self.logFilePath)

                success = LogFileTool.append_log_entry(self.logFilePath, message, level, sourceName)

                if success == False:
                    if FolderTool.create_folder(os.path.dirname(self.logFilePath), createParents=True):
                        success = LogFileTool.append_log_entry(self.logFilePath, message, level, sourceName)

        return success

    def get_log_file(self):
        """
            method used for get the log of the server, with its informations

                return:
                    LogFile (None if the server has no log)
        """
        logFile = None

        if self.logFilePath != "":
            logFile = LogFile(filePath=self.logFilePath)

        return logFile

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (the new address and the new port are used at the next start)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "networkServerName":
                        self.networkServerName = updateData[key]
                        success = True

                    elif key == "networkServerAddress":
                        self.networkServerAddress = updateData[key]
                        success = True

                    elif key == "networkServerPort":
                        self.networkServerPort = updateData[key]
                        success = True

                    elif key == "networkServerMaxClients":
                        self.networkServerMaxClients = updateData[key]
                        success = True

                    elif key == "logFilePath":
                        self.logFilePath = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the work of the server and its secret key are not given: only its settings are saved)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'networkServerName': self.networkServerName,
                    'networkServerAddress': self.networkServerAddress,
                    'networkServerPort': self.networkServerPort,
                    'networkServerMaxClients': self.networkServerMaxClients,
                    'logFilePath': self.logFilePath
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.networkServerName = data['networkServerName']
                    self.networkServerAddress = data['networkServerAddress']
                    self.networkServerPort = data['networkServerPort']
                    self.networkServerMaxClients = data['networkServerMaxClients']
                    self.logFilePath = data['logFilePath']

                    if MainClass.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class
            (the address and the secret key are not written)

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                networkServerName: {self.networkServerName}\n\
                networkServerPort: {self.networkServerPort}\n\
                networkServerMaxClients: {self.networkServerMaxClients}\n\
                logFilePath: {self.logFilePath}\n\
                networkServerIsRunning: {self.networkServerIsRunning}\n\
                networkServerClientsCount: {self.networkServerClientsCount}\n")
        else:
            return NOT_CONFORM_TEXT
