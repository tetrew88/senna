"""extra import"""
import os
import threading
from datetime import datetime, timezone

"""core imports"""
from globalValues import NETWORK_SERVER_PORT
from globalValues import NETWORK_IDENTIFICATION_TIMEOUT
from globalValues import NETWORK_CLIENT_FIRST_DELAY
from globalValues import NETWORK_CLIENT_MAX_DELAY
from globalValues import NETWORK_CLIENT_CHECK_INTERVAL
from globalValues import NETWORK_CLIENT_STOP_TIMEOUT
from globalValues import NETWORK_CLIENT_START_MARGIN
from globalValues import CLIENT_IDENTIFICATION_SUBJECT
from globalValues import CLIENT_ACCEPTED_SUBJECT
from globalValues import NETWORK_EVENT_SUBJECT
from globalValues import UNKNOWN_NETWORK_PORT
from globalValues import NETWORK_DISCOVERY_DURATION
from globalValues import NETWORK_SERVER_LISTEN_INTERVAL
from globalValues import SENNA_HOST_CLIENT
from globalValues import SENNA_HOST_SERVER
from globalValues import ALL_NETWORK_ADDRESSES
from globalValues import LOCAL_NETWORK_ADDRESS
from globalValues import NETWORK_WAIT_TIMEOUT
from globalValues import MAX_NETWORK_DATA_SIZE
from globalValues import MAX_MESSAGE_AGE
from globalValues import MONITOR_WAIT_INTERVAL
from globalValues import MAX_LOG_SIZE
from globalValues import BASIC_LOG_LEVEL
from classes.mainClass import *
from classes.events.event import Event
from classes.events.errors.error import Error
from classes.messages.message import Message
from classes.networks.networkServer import NetworkServer
from classes.registries.classRegistry import ClassRegistry
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.tools.networkTools.networkDiscoveryTool import NetworkDiscoveryTool
from classes.tools.networkTools.networkTool import NetworkTool
from classes.tools.fileTools.logFileTools.logFileTool import LogFileTool
from classes.tools.folderTools.folderTool import FolderTool
from classes.utils.files.logFiles.logFile import LogFile

"""basic values"""
BASIC_DESCRIPTION = "instance of network client"
BASIC_CLASS_DESCRIPTION = "class which connects a program to a network server, sends it messages and events, and receives its own ones"

class NetworkClient(MainClass):
    """
        class which connects a program to a network server, sends it messages and events, and receives its own ones:
        it works in the background, the program which starts it continues during this time

            life of the connection:
                the client connects to the server, then it sends a first message which gives its name
                the server answers: the client is connected, each side can send a message at any time
                if the server does not answer or if the connection is lost, the client tries again by itself until its stop:
                    it waits 1 second before the first new try, then 2, 4, 8... up to 30 seconds

            address of the server:
                it can stay empty (networkClientServerAddress=""): the client then finds the server by itself on the local network, from its name
                (the server must be visible from the network: see NetworkServer. Its port is found too, networkClientServerPort is not used)
                the client also announces itself on the network, except if its server is on its own computer

            a received message is refused if:
                it is not encrypted and signed with the secret key of the client
                it is made for another program, or it does not come from the awaited server
                it is too old, or it was signed before the start of the client
                it was already received

            example:
                class KitchenClient(NetworkClient):
                    def on_message(self, message):
                        event = message.create_content_instance(self.networkClientRegistry, Event)

                        if event is not None:
                            print(event.event)

                client = KitchenClient(networkClientName="kitchen", networkClientServerName="homeAutomationSystem", networkClientServerAddress="192.168.1.10", readOnly=False)
                client.start(secretKey)

                if client.wait_connection(10):
                    client.send_message(Message(messageSubject="getTemperature"))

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

                networkClientName: str
                networkClientServerName: str
                networkClientServerAddress: str
                networkClientServerPort: int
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

                network client informations (they are used at the next connection if they change):
                    networkClientName: name of the client on the network, each client of a server has its own name (str)
                    networkClientServerName: name of the server: a message which comes from another program is refused (str)
                    networkClientServerAddress: ip address of the server, or name of its computer (str ("127.0.0.1": the server is on this computer, "": the client finds it by itself))
                    networkClientServerPort: port listened by the server (int)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)

                network client work informations (never saved: a client loaded from a dict is not started):
                    networkClientIsRunning: allow to know if the client works in the background, connected or not (bool) (readonly)
                    networkClientIsConnected: allow to know if the server has accepted the client, and if the connection is still open (bool) (readonly)
                    networkClientRegistry: registry given to start, it allows to build again the received events (ClassRegistry (None: the client was never started)) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NetworkClient)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NetworkClient)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NetworkClient)

                check methods:
                    check_networkClientName_conformity: method used for check the conformity of the networkClientName attribute (return: bool)
                    check_networkClientServerName_conformity: method used for check the conformity of the networkClientServerName attribute (return: bool)
                    check_networkClientServerAddress_conformity: method used for check the conformity of the networkClientServerAddress attribute (return: bool)
                    check_networkClientServerPort_conformity: method used for check the conformity of the networkClientServerPort attribute (return: bool)
                    check_logFilePath_conformity: method used for check the conformity of the logFilePath attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                network client manipulation methods:
                    start: method used for start the client in the background, it connects by itself (return: bool (False if it is not started))
                    stop: method used for close the connection and stop the client (return: bool (True if the client is stopped))
                    wait: method used for wait for the end of the client (return: bool (True if the client is stopped))
                    wait_connection: method used for wait until the server accepts the client (return: bool (True if the client is connected))
                    join_thread: method used by stop and wait for wait for the end of the work in progress (return: None)

                send methods:
                    send_message: method used for send a message to the server (return: bool (True if it is sent))
                    send_event: method used for send an event or an error to the server (return: bool (True if it is sent))
                    create_event_message: method used by send_event for put an event in a message (return: Message (None if it is refused))
                    transmit_message: method used for sign a copy of a message and send it on a connection (return: dict ({"message": Message, "failure": str ("" if it is sent)}))

                methods written again by the daughters and the mods:
                    on_message: method called for each accepted message (return: None)
                    on_event: method called for each event of the client (return: None)
                    is_announced: method used for know if the client must be announced on the network (return: bool)
                    is_event_logged: method used for know if an event must be written in the log (return: bool)
                    get_event_classes: method used for get the classes of the events of the client (return: dict)
                    get_event_text: method used for get the text of an event written in the log (return: str)
                    get_event_log_level: method used for get the level of an event in the log (return: str)

                background methods:
                    keep_connection: method executed in the background, it connects the client again and again until the stop (return: None)
                    start_announcements: method used by start for announce the client on the network in the background (return: bool (False if it is not announced))
                    find_server: method used by connect for find the server on the network from its name (return: SennaHost (None if it is not found))
                    connect: method used for open a connection and give the name of the client to the server (return: str (reason of the failure, "" if the client is connected))
                    identify: method used by connect for send the first message and wait for the answer (return: str (reason of the failure, "" if the client is connected))
                    listen_server: method used for receive the messages of the server until the end of the connection (return: None)
                    end_connection: method used for close the connection and forget it (return: bool (False if there is no connection))

                message methods:
                    receive_message: method used for check a received data, then give its message to on_message (return: bool (True if the message is accepted))
                    read_message: method used for decrypt the received data and build its message (return: Message (None if the data is not a message))
                    check_message: method used for know if a message must be refused (return: dict ({"operation": str ("" if the message is accepted), "message": Message, "subEvent": str}))
                    is_message_too_old: method used for know if a message is too old, or signed before the start of the client (return: bool)
                    remember_message: method used for keep the uuid of an accepted message (return: bool (False if it was already received))
                    process_message: method used for give an accepted message to on_message (return: bool (False if on_message failed))

                event methods:
                    emit_event: method used for write an event in the log, then give it to on_event (return: bool (False if on_event is not called or failed))
                    emit_network_client_event: method used for create an event about the client and emit it (return: bool)
                    emit_message_event: method used for create an event about a message and emit it (return: bool)

                log methods:
                    write_log: method used for write a message in the log of the client (return: bool)
                    get_log_file: method used for get the log of the client (return: LogFile (None if the client has no log))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (a locked client can not be started, stopped or modified, but if it is started it continues to receive, to send and to connect again)
            (a message sent when the client is not connected is not kept: send_message gives False)
            (the messages are encrypted with the secret key: somebody who listens to the network only sees which computers talk together, when, and the size of the messages)
            (somebody who steals the secret key can read all the messages, also the old ones that he recorded: keep it in a protected file)
    """

    def __init__(self, networkClientName: str = "", networkClientServerName: str = "", networkClientServerAddress: str = LOCAL_NETWORK_ADDRESS, networkClientServerPort: int = NETWORK_SERVER_PORT, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "NetworkClient", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NetworkClient", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if networkClientName == "" or NetworkServer.check_name_conformity(networkClientName):
                if networkClientServerName == "" or NetworkServer.check_name_conformity(networkClientServerName):
                    if networkClientServerAddress == "" or NetworkTool.check_host_conformity(networkClientServerAddress):
                        if NetworkTool.check_port_conformity(networkClientServerPort):
                            if self.check_attribute_type_conformity(logFilePath, str):
                                self._networkClientName = networkClientName
                                self._networkClientServerName = networkClientServerName
                                self._networkClientServerAddress = networkClientServerAddress
                                self._networkClientServerPort = networkClientServerPort
                                self._logFilePath = logFilePath

                                # work of the client: never saved
                                self._networkClientRegistry = None
                                self._secretKey = ""
                                self._startTime = 0.0

                                # connection to the server: a dict, see connect (None: no connection)
                                self._server = None

                                # messages accepted a short time ago: {uuid: datetime of the message}
                                self._receivedMessages = {}

                                # thread: work done by the program at the same time as the first one, it connects and it receives
                                self._thread = None

                                # request read by the thread: it ends when it is set
                                self._stopRequest = threading.Event()

                                # lock of the connection: it is kept a very short time, never during a sending or a call of on_message or on_event
                                self._connectionLock = threading.Lock()

                                # lock of on_message and on_event: they are called one after the other, never at the same time
                                self._callLock = threading.RLock()
                                self._callThread = None
                                self._eventInProgress = False
                            else:
                                raise TypeError("logFilePath must be str")
                        else:
                            raise TypeError("networkClientServerPort must be a number from 1 to 65535")
                    else:
                        raise TypeError("networkClientServerAddress must be an ip address, the name of a computer, or empty")
                else:
                    raise TypeError("networkClientServerName must be a short text without invisible character")
            else:
                raise TypeError("networkClientName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def networkClientName(self):
        return self._networkClientName

    @networkClientName.setter
    def networkClientName(self, value):
        if self.readOnly == False:
            if value == "" or NetworkServer.check_name_conformity(value):
                self._networkClientName = value
                self.update_update_informations()
            else:
                raise TypeError("networkClientName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def networkClientServerName(self):
        return self._networkClientServerName

    @networkClientServerName.setter
    def networkClientServerName(self, value):
        if self.readOnly == False:
            if value == "" or NetworkServer.check_name_conformity(value):
                self._networkClientServerName = value
                self.update_update_informations()
            else:
                raise TypeError("networkClientServerName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def networkClientServerAddress(self):
        return self._networkClientServerAddress

    @networkClientServerAddress.setter
    def networkClientServerAddress(self, value):
        if self.readOnly == False:
            if value == "" or NetworkTool.check_host_conformity(value):
                self._networkClientServerAddress = value
                self.update_update_informations()
            else:
                raise TypeError("networkClientServerAddress must be an ip address, the name of a computer, or empty")
        else:
            raise PermissionError("readOnly class")

    @property
    def networkClientServerPort(self):
        return self._networkClientServerPort

    @networkClientServerPort.setter
    def networkClientServerPort(self, value):
        if self.readOnly == False:
            if NetworkTool.check_port_conformity(value):
                self._networkClientServerPort = value
                self.update_update_informations()
            else:
                raise TypeError("networkClientServerPort must be a number from 1 to 65535")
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
    def networkClientIsRunning(self):
        thread = self._thread

        return thread is not None and thread.is_alive()

    @networkClientIsRunning.setter
    def networkClientIsRunning(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def networkClientIsConnected(self):
        with self._connectionLock:
            server = self._server

        return server is not None and server["isIdentified"] and NetworkTool.check_connection_conformity(server["connection"])

    @networkClientIsConnected.setter
    def networkClientIsConnected(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def networkClientRegistry(self):
        return self._networkClientRegistry

    @networkClientRegistry.setter
    def networkClientRegistry(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_networkClientName_conformity(self):
        """
            method used for check the networkClientName attribute conformity

                return:
                    bool
        """
        networkClientNameIsConform = False

        if self.networkClientName == "" or NetworkServer.check_name_conformity(self.networkClientName):
            networkClientNameIsConform = True

        return networkClientNameIsConform

    def check_networkClientServerName_conformity(self):
        """
            method used for check the networkClientServerName attribute conformity

                return:
                    bool
        """
        networkClientServerNameIsConform = False

        if self.networkClientServerName == "" or NetworkServer.check_name_conformity(self.networkClientServerName):
            networkClientServerNameIsConform = True

        return networkClientServerNameIsConform

    def check_networkClientServerAddress_conformity(self):
        """
            method used for check the networkClientServerAddress attribute conformity

                return:
                    bool
        """
        networkClientServerAddressIsConform = False

        if self.networkClientServerAddress == "" or NetworkTool.check_host_conformity(self.networkClientServerAddress):
            networkClientServerAddressIsConform = True

        return networkClientServerAddressIsConform

    def check_networkClientServerPort_conformity(self):
        """
            method used for check the networkClientServerPort attribute conformity

                return:
                    bool
        """
        networkClientServerPortIsConform = False

        if NetworkTool.check_port_conformity(self.networkClientServerPort):
            networkClientServerPortIsConform = True

        return networkClientServerPortIsConform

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
            if (self.check_networkClientName_conformity() and self.check_networkClientServerName_conformity()
                    and self.check_networkClientServerAddress_conformity() and self.check_networkClientServerPort_conformity()
                    and self.check_logFilePath_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """network client manipulation methods"""
    def start(self, secretKey: str, registry: ClassRegistry = None):
        """
            method used for start the client in the background: it connects to the server by itself, and again after each cut
                - secretKey: key shared by all the programs, see Message.create_secret_key. It is never saved with the client
                - registry: registry which knows the classes of the mods, None for only use the classes of the core
            (True does not mean that the client is already connected: the server can be off, use wait_connection for wait for it)

                return:
                    bool (False if the client is locked, already started, or if it can not start: the reason is in the event)
        """
        success = False

        # the connection waits for the end of the method: "started" is always the first event
        with self._callLock:
            if self.readOnly == False and self.networkClientIsRunning == False:
                failure = ""

                if self.networkClientName == "":
                    failure = "client without name"

                elif self.networkClientServerName == "":
                    failure = "server without name"

                elif self.networkClientName == self.networkClientServerName:
                    failure = "client with the name of the server"

                elif Message.check_secret_key_conformity(secretKey) == False:
                    failure = "secret key not conform"

                elif registry is not None and self.check_attribute_type_conformity(registry, ClassRegistry) == False:
                    failure = "registry not conform"

                else:
                    self._secretKey = secretKey

                    if registry is None:
                        self._networkClientRegistry = ClassRegistry()
                    else:
                        self._networkClientRegistry = registry

                    # monotonic: clock which never goes back, even if the hour of the computer is changed
                    self._startTime = time.monotonic()

                    # a new request for each start: the old one asked the end
                    self._stopRequest = threading.Event()

                    try:
                        # daemon: the program can end without waiting for the client
                        connectionThread = threading.Thread(target=self.keep_connection, args=(self._stopRequest,), daemon=True)
                        connectionThread.start()
                        self._thread = connectionThread
                    except Exception as error:
                        self._secretKey = ""
                        failure = type(error).__name__

                if failure == "":
                    success = True
                    self.start_announcements(self._stopRequest)
                    self.emit_network_client_event("started")
                else:
                    self.emit_network_client_event("failedStart", failure)

        return success

    def stop(self, timeout: float = NETWORK_CLIENT_STOP_TIMEOUT):
        """
            method used for stop the client: the connection is closed, the on_message in progress is finished before
            (timeout: maximum duration in seconds given to the work in progress)

                return:
                    bool (True if the client is stopped, False if it is locked, not started, or if the work in progress is too long)
        """
        success = False

        if self.readOnly == False and self.networkClientIsRunning and NetworkTool.check_timeout_conformity(timeout):
            self._stopRequest.set()

            with self._connectionLock:
                server = self._server

            # a thread which waits for a data wakes up when its connection is closed
            if server is not None:
                NetworkTool.close_connection(server["connection"])

            # called by on_message or on_event: the client can not wait for its own end, it ends just after them
            if self._callThread is threading.current_thread():
                success = True
            else:
                self.join_thread(timeout)
                success = self.networkClientIsRunning == False

                if success:
                    # nobody needs the key anymore
                    self._secretKey = ""

            if success:
                self.emit_network_client_event("stopped")
            else:
                # the request stays: the client ends after its work in progress
                self.emit_network_client_event("failedStop")

        return success

    def wait(self, timeout: float = None):
        """
            method used for wait for the end of the client: the program does nothing else during this time
            (timeout: maximum duration in seconds, None for wait without limit)

                return:
                    bool (True if the client is stopped)
        """
        if timeout is None or NetworkTool.check_timeout_conformity(timeout):
            limit = None

            if timeout is not None:
                limit = time.monotonic() + timeout

            while (self.networkClientIsRunning and self._callThread is not threading.current_thread()
                   and (limit is None or time.monotonic() < limit)):
                duration = MONITOR_WAIT_INTERVAL

                if limit is not None:
                    duration = max(0, min(duration, limit - time.monotonic()))

                self.join_thread(duration)

        return self.networkClientIsRunning == False

    def wait_connection(self, timeout: float = None):
        """
            method used for wait until the server accepts the client: the program does nothing else during this time
                - timeout: maximum duration in seconds, None for wait without limit
                - on_message and on_event can not wait: the client connects after them, the answer is given immediately

                return:
                    bool (True if the client is connected)
        """
        if timeout is None or NetworkTool.check_timeout_conformity(timeout):
            limit = None

            if timeout is not None:
                limit = time.monotonic() + timeout

            while (self.networkClientIsConnected == False and self.networkClientIsRunning
                   and self._callThread is not threading.current_thread()
                   and (limit is None or time.monotonic() < limit)):
                time.sleep(NETWORK_CLIENT_CHECK_INTERVAL)

        return self.networkClientIsConnected

    def join_thread(self, duration: float):
        """
            method used by stop and wait for wait for the end of the work in progress
            (duration: maximum duration in seconds)

                return:
                    None
        """
        thread = self._thread

        if thread is not None:
            thread.join(duration)

    """send methods"""
    def send_message(self, message: Message):
        """
            method used for send a message to the server
                - the client sends a copy: it writes the sender, the recipient and the signature on it, the message given does not change
                - True does not mean that the server has read the message: it must answer for confirm it
                - if the client is not connected, the message is not kept: the program chooses if it must be sent again later
                - a server which does not answer anymore can block the method during a few seconds

                example:
                    client.send_message(Message(messageSubject="temperature", messageContent={"value": 20.5}))

                return:
                    bool (True if the message is sent)
        """
        success = False

        if self.check_attribute_type_conformity(message, Message):
            sentMessage = None

            with self._connectionLock:
                server = self._server

            if server is None or server["isIdentified"] == False:
                failure = "server not connected"
            else:
                result = self.transmit_message(server, message)
                sentMessage = result["message"]
                failure = result["failure"]

            if failure == "":
                success = True
                self.emit_message_event("sent", sentMessage)
            else:
                self.emit_message_event("failedSend", sentMessage, failure)

        return success

    def send_event(self, event: Event):
        """
            method used for send an event or an error to the server
            (the server builds it again with message.create_content_instance(registry, Event), the event of a mod must be in the two registries)

                example:
                    client.send_event(Event(event="door opened"))

                return:
                    bool (True if the event is sent)
        """
        success = False
        message = self.create_event_message(event)

        if message is not None:
            success = self.send_message(message)

        return success

    def create_event_message(self, event: Event):
        """
            method used by send_event for put an event in a message

                return:
                    Message (None if the client was never started, if the event is not conform, or if its class is not in the registry)
        """
        message = None

        if self.check_attribute_type_conformity(event, Event) and self.networkClientRegistry is not None:
            newMessage = Message(messageSender=self.networkClientName, messageSubject=NETWORK_EVENT_SUBJECT, readOnly=False)

            try:
                if newMessage.set_content_from_instance(event, self.networkClientRegistry):
                    message = newMessage
            except Exception as error:
                message = None

            if message is None:
                self.emit_message_event("failedSend", newMessage, "event not conform or not in the registry")

        return message

    def transmit_message(self, server: dict, message: Message):
        """
            method used for sign a copy of a message and send it on a connection
                - message: copy sent, None if the message given is not conform
                - failure: reason of the failure, "" if the message is sent

                return:
                    dict ({"message": Message, "failure": str})
        """
        sentMessage = None
        failure = ""

        try:
            copiedMessage = message.clone(readOnly=False)

            if copiedMessage == False:
                failure = "message not conform"
            else:
                sentMessage = copiedMessage
                sentMessage.messageSender = server["clientName"]
                sentMessage.messageRecipient = server["serverName"]

                if sentMessage.sign(self._secretKey) == False:
                    failure = "message not signed"
                else:
                    data = EncryptionTool.encrypt_data(sentMessage.to_bytes(), self._secretKey)

                    if data == b"":
                        failure = "message not encrypted"

                    elif len(data) > MAX_NETWORK_DATA_SIZE:
                        failure = "message too big"
                    else:
                        # only one sending at the same time on a connection: two mixed messages could not be read
                        with server["sendLock"]:
                            if NetworkTool.send_data(server["connection"], data) == False:
                                failure = "connection lost"

        except Exception as error:
            failure = type(error).__name__

        return {"message": sentMessage, "failure": failure}

    """methods written again by the daughters and the mods"""
    def on_message(self, message: Message):
        """
            method called for each accepted message: written again for react to them (an answer, a routine, an event of the server...)
                - an event sent by the server arrives here: its messageSubject is NETWORK_EVENT_SUBJECT, create_content_instance builds it again
                - the messages are given one after the other: a long work delays the next ones

                example:
                    class MyClient(NetworkClient):
                        def on_message(self, message):
                            event = message.create_content_instance(self.networkClientRegistry, Event)

                            if event is not None and event.subEvent == "good night":
                                self.send_message(Message(messageSubject="lightsOff"))

                return:
                    None
        """
        pass

    def on_event(self, event: Event):
        """
            method called for each event and each error of the client: written again for react to them (the connection is lost, a message is refused...)
                - the events sent by the server are not given here, but to on_message
                - an event created by the work of on_event is not given to on_event: they would follow each other without end

                example:
                    class MyClient(NetworkClient):
                        def on_event(self, event):
                            if isinstance(event, NetworkClientConnected):
                                self.send_message(Message(messageSubject="getTemperature"))

                return:
                    None
        """
        pass

    def is_announced(self):
        """
            method used for know if the client must be announced on the network
            (written again by a mod which wants a discreet client)

                return:
                    bool (False if the server is on the computer of the client: they do not use the network)
        """
        return NetworkDiscoveryTool.is_local_address(self.networkClientServerAddress) == False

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
            method used for get the classes of the events of the client: written again by a client which has its own events
            (imported here and not at the beginning of the file: these events import the class NetworkClient)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.networkClientEvents.networkClientOperationEvents.networkClientStarted import NetworkClientStarted
        from classes.events.networkClientEvents.networkClientOperationEvents.networkClientStopped import NetworkClientStopped
        from classes.events.networkClientEvents.networkClientOperationEvents.networkClientConnected import NetworkClientConnected
        from classes.events.networkClientEvents.networkClientOperationEvents.networkClientDisconnected import NetworkClientDisconnected
        from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedStartNetworkClient import FailedStartNetworkClient
        from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedStopNetworkClient import FailedStopNetworkClient
        from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedConnectNetworkClient import FailedConnectNetworkClient
        from classes.events.errors.networkClientErrors.networkClientOperationErrors.failedProcessNetworkClientMessage import FailedProcessNetworkClientMessage
        from classes.events.messageEvents.messageOperationEvents.messageSent import MessageSent
        from classes.events.messageEvents.messageOperationEvents.messageReceived import MessageReceived
        from classes.events.errors.messageErrors.messageOperationErrors.failedSendMessage import FailedSendMessage
        from classes.events.errors.messageErrors.messageOperationErrors.failedReceiveMessage import FailedReceiveMessage
        from classes.events.errors.messageErrors.messageOperationErrors.invalidMessageSignature import InvalidMessageSignature
        from classes.events.errors.messageErrors.messageOperationErrors.messageRefused import MessageRefused
        from classes.events.errors.messageErrors.messageOperationErrors.messageTooOld import MessageTooOld
        from classes.events.errors.messageErrors.messageOperationErrors.messageAlreadyReceived import MessageAlreadyReceived

        return {
            "started": NetworkClientStarted,
            "stopped": NetworkClientStopped,
            "connected": NetworkClientConnected,
            "disconnected": NetworkClientDisconnected,
            "failedStart": FailedStartNetworkClient,
            "failedStop": FailedStopNetworkClient,
            "failedConnect": FailedConnectNetworkClient,
            "failedProcess": FailedProcessNetworkClientMessage,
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
                    "network client disconnected: connection lost"

                return:
                    str
        """
        text = event.event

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
            method used by start for announce the client on the network in the background, until its stop
            (a client listens on no port: its port is unknown. A client which can not be announced works normally)

                return:
                    bool (False if the client is not announced)
        """
        success = False

        try:
            if self.is_announced():
                announcement = (self.networkClientName, SENNA_HOST_CLIENT, UNKNOWN_NETWORK_PORT, self._secretKey, ALL_NETWORK_ADDRESSES, stopRequest)
                threading.Thread(target=NetworkDiscoveryTool.repeat_announcements, args=announcement, daemon=True).start()
                success = True
        except Exception as error:
            self.write_log(f"network client not announced: {type(error).__name__}", "ERROR")

        return success

    def keep_connection(self, stopRequest: threading.Event):
        """
            method executed in the background by start: it connects the client, receives the messages, and connects again after each cut, until the stop
                - the same failure is only told one time: a server which is off during one night does not fill the log
                - the wait between two tries becomes longer and longer: a server which restarts is not overloaded by its clients

                return:
                    None
        """
        delay = NETWORK_CLIENT_FIRST_DELAY
        lastFailure = ""

        while stopRequest.is_set() == False:
            connectionTime = time.monotonic()

            try:
                failure = self.connect(stopRequest)

                if failure == "":
                    self.listen_server(self._server, stopRequest)

                    # the connection was good for a long time: the next cut is a new one, the server is quickly tried again
                    if time.monotonic() - connectionTime >= NETWORK_CLIENT_MAX_DELAY:
                        delay = NETWORK_CLIENT_FIRST_DELAY

            except Exception as error:
                failure = type(error).__name__

            if stopRequest.is_set():
                self.end_connection()
            else:
                self.end_connection("connection lost")

                if failure != "" and failure != lastFailure:
                    self.emit_network_client_event("failedConnect", failure)

                lastFailure = failure

                # the stop wakes up this wait
                stopRequest.wait(delay)
                delay = min(delay * 2, NETWORK_CLIENT_MAX_DELAY)

    def connect(self, stopRequest: threading.Event):
        """
            method used for open a connection and give the name of the client to the server
            (the names are kept with the connection: if they are changed, they are used at the next one)

                return:
                    str (reason of the failure, "" if the client is connected)
        """
        address = self.networkClientServerAddress
        port = self.networkClientServerPort

        if address == "":
            host = self.find_server(stopRequest)

            if host is not None:
                address = host.hostAddress
                port = host.hostPort

        # an empty address is refused by the tool: there is no connection
        result = NetworkTool.try_connection(address, port)

        if address == "":
            failure = "server not found on the network"

        elif result["connection"] is None:
            failure = f"server not reachable: {result['state']}"
        else:
            server = {
                "connection": result["connection"],
                "clientName": self.networkClientName,
                "serverName": self.networkClientServerName,
                "sendLock": threading.Lock(),
                "isIdentified": False
            }

            with self._connectionLock:
                self._server = server

            failure = self.identify(server, stopRequest)

        return failure

    def find_server(self, stopRequest: threading.Event):
        """
            method used by connect for find the server on the network from its name: it listens to the announcements during a few seconds
            (only a program which knows the secret key can announce itself)

                return:
                    SennaHost (None if the server is not found, or if the stop is asked)
        """
        server = None
        listener = NetworkDiscoveryTool.start_listening_announcements()

        if listener is not None:
            limit = time.monotonic() + NETWORK_DISCOVERY_DURATION

            while server is None and stopRequest.is_set() == False and time.monotonic() < limit:
                # short waits: the stop of the client is quickly seen
                host = NetworkDiscoveryTool.receive_announcement(listener, self._secretKey, NETWORK_SERVER_LISTEN_INTERVAL)

                if host is not None and host.hostName == self.networkClientServerName and host.sennaHostRole == SENNA_HOST_SERVER:
                    server = host

            NetworkDiscoveryTool.close_connection(listener)

        return server

    def identify(self, server: dict, stopRequest: threading.Event):
        """
            method used by connect for send the first message, then wait for the answer of the server
                - the first good message of the server proves that the client is accepted: it is not always the answer, the server can send an event just before it
                - the server never says why it refuses a client: other secret key, other server name, too many clients...

                return:
                    str (reason of the failure, "" if the client is connected)
        """
        failure = self.transmit_message(server, Message(messageSubject=CLIENT_IDENTIFICATION_SUBJECT))["failure"]
        limit = time.monotonic() + NETWORK_IDENTIFICATION_TIMEOUT

        while failure == "" and server["isIdentified"] == False:
            remainingTime = limit - time.monotonic()

            if stopRequest.is_set():
                failure = "client stopped"

            elif NetworkTool.check_connection_conformity(server["connection"]) == False:
                failure = "client refused by the server"

            elif remainingTime <= 0:
                failure = "no answer of the server"

            else:
                data = NetworkTool.receive_data(server["connection"], remainingTime)

                # an empty data only says "i am still there"
                if data is not None and data != b"" and stopRequest.is_set() == False:
                    # a program which can not prove that it is the server has no second chance
                    if self.receive_message(server, data) == False:
                        failure = "answer of the server refused"

        return failure

    def listen_server(self, server: dict, stopRequest: threading.Event):
        """
            method used for receive the messages of the server until the end of the connection

                return:
                    None
        """
        connection = server["connection"]

        try:
            while stopRequest.is_set() == False and NetworkTool.check_connection_conformity(connection):
                data = NetworkTool.receive_data(connection, NETWORK_WAIT_TIMEOUT)

                if data is None:
                    # nothing received: the server is silent, or the connection is lost
                    if NetworkTool.is_connection_alive(connection) == False:
                        NetworkTool.close_connection(connection)

                # an empty data only says "i am still there"
                elif data != b"" and stopRequest.is_set() == False:
                    self.receive_message(server, data)

        except Exception as error:
            self.emit_message_event("failedReceive", None, type(error).__name__)

    def end_connection(self, reason: str = ""):
        """
            method used for close the connection and forget it
            (reason: text written in the event, "" for a normal end. The event is only emitted if the server had accepted the client)

                return:
                    bool (False if there is no connection)
        """
        success = False

        with self._connectionLock:
            server = self._server
            self._server = None

        if server is not None:
            success = True
            NetworkTool.close_connection(server["connection"])

            if server["isIdentified"]:
                self.emit_network_client_event("disconnected", reason)

        return success

    """message methods"""
    def receive_message(self, server: dict, data: bytes):
        """
            method used for check a received data, then give its message to on_message

                return:
                    bool (True if the message is accepted)
        """
        success = False
        message = self.read_message(data)
        refusal = self.check_message(server, message)

        if refusal["operation"] == "":
            success = True

            if server["isIdentified"] == False:
                # the server knows the secret key and it answers: the client is connected
                server["isIdentified"] = True
                self.emit_network_client_event("connected")

            self.emit_message_event("received", message)

            # the answer to the identification is not a message for the program
            if message.messageSubject != CLIENT_ACCEPTED_SUBJECT:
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

    def check_message(self, server: dict, message: Message):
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
            refusal["subEvent"] = server["serverName"]

        elif message.messageRecipient != server["clientName"]:
            refusal["operation"] = "messageRefused"
            refusal["subEvent"] = "message for another program"

        elif message.messageSender != server["serverName"]:
            # another client also knows the secret key: it can not take the place of the server
            refusal["operation"] = "messageRefused"
            refusal["subEvent"] = "message of another program"

        elif self.is_message_too_old(message):
            refusal["operation"] = "tooOld"

        elif self.remember_message(message) == False:
            refusal["operation"] = "alreadyReceived"

        return refusal

    def is_message_too_old(self, message: Message):
        """
            method used for know if a message is too old
            (a message signed before the start is refused: the client does not know anymore if it was already received)

                return:
                    bool
        """
        messageIsTooOld = True

        if message.is_recent(MAX_MESSAGE_AGE) and message.isExpired == False:
            age = (datetime.now(timezone.utc) - message.messageDatetime).total_seconds()
            workDuration = time.monotonic() - self._startTime

            if age <= workDuration + NETWORK_CLIENT_START_MARGIN:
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

        with self._connectionLock:
            for messageUuid in list(self._receivedMessages.keys()):
                if (now - self._receivedMessages[messageUuid]).total_seconds() > MAX_MESSAGE_AGE:
                    del self._receivedMessages[messageUuid]

            if message.uuid not in self._receivedMessages:
                self._receivedMessages[message.uuid] = message.messageDatetime
                success = True

        return success

    def process_message(self, message: Message):
        """
            method used for give an accepted message to on_message
            (an error in the on_message of a mod never stops the client: it is given to on_event)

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
                self.emit_network_client_event("failedProcess", type(error).__name__)

            self._callThread = previousThread

        return success

    """event methods"""
    def emit_event(self, event: Event):
        """
            method used for write an event in the log, then give it to on_event
                - an error in the on_event of a mod never stops the client: it is only written in the log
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

    def emit_network_client_event(self, operation: str, subEvent: str = ""):
        """
            method used for create an event about the client and emit it
            (operation: key of get_event_classes, example: "started")

                return:
                    bool
        """
        event = self.get_event_classes()[operation](subEvent=subEvent, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_networkClient(self)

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
            method used for write a message in the log of the client
            (the folder of the log is created if it does not exist, and a log too big becomes an archive)

                return:
                    bool (False if the client has no log, or if the log can not be written)
        """
        success = False

        if self.logFilePath != "":
            with self._callLock:
                sourceName = self.networkClientName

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
            method used for get the log of the client, with its informations

                return:
                    LogFile (None if the client has no log)
        """
        logFile = None

        if self.logFilePath != "":
            logFile = LogFile(filePath=self.logFilePath)

        return logFile

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (the new names, the new address and the new port are used at the next connection)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "networkClientName":
                        self.networkClientName = updateData[key]
                        success = True

                    elif key == "networkClientServerName":
                        self.networkClientServerName = updateData[key]
                        success = True

                    elif key == "networkClientServerAddress":
                        self.networkClientServerAddress = updateData[key]
                        success = True

                    elif key == "networkClientServerPort":
                        self.networkClientServerPort = updateData[key]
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
            (the work of the client and its secret key are not given: only its settings are saved)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'networkClientName': self.networkClientName,
                    'networkClientServerName': self.networkClientServerName,
                    'networkClientServerAddress': self.networkClientServerAddress,
                    'networkClientServerPort': self.networkClientServerPort,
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
                    self.networkClientName = data['networkClientName']
                    self.networkClientServerName = data['networkClientServerName']
                    self.networkClientServerAddress = data['networkClientServerAddress']
                    self.networkClientServerPort = data['networkClientServerPort']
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
            (the address of the server and the secret key are not written)

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                networkClientName: {self.networkClientName}\n\
                networkClientServerName: {self.networkClientServerName}\n\
                networkClientServerPort: {self.networkClientServerPort}\n\
                logFilePath: {self.logFilePath}\n\
                networkClientIsRunning: {self.networkClientIsRunning}\n\
                networkClientIsConnected: {self.networkClientIsConnected}\n")
        else:
            return NOT_CONFORM_TEXT