"""extra import"""
import os
import socket
import time

"""core imports"""
from globalValues import ALL_NETWORK_ADDRESSES
from globalValues import HOST_PAIRING_ALREADY_STARTED
from globalValues import HOST_PAIRING_CODE_REFUSED
from globalValues import HOST_PAIRING_DURATION
from globalValues import HOST_PAIRING_KEY_EXISTS
from globalValues import HOST_PAIRING_KEY_NOT_SAVED
from globalValues import HOST_PAIRING_LISTEN_INTERVAL
from globalValues import HOST_PAIRING_LOCKED
from globalValues import HOST_PAIRING_NO_ANSWER
from globalValues import HOST_PAIRING_NO_NAME
from globalValues import HOST_PAIRING_NOT_CONFORM
from globalValues import HOST_PAIRING_PORT_NOT_OPENED
from globalValues import HOST_PAIRING_REFUSED_ANSWER
from globalValues import HOST_PAIRING_STEP_CENTRAL
from globalValues import HOST_PAIRING_STEP_NEW_HOST
from globalValues import HOST_PAIRING_STEP_NOT_SAVED
from globalValues import HOST_PAIRING_STEP_SAVED
from globalValues import HOST_PAIRING_STEP_SECRET_KEY
from globalValues import HOST_PAIRING_STOP_TIMEOUT
from globalValues import HOST_PAIRING_TIMEOUT
from globalValues import HOST_PAIRING_TOO_LONG
from globalValues import HOST_PAIRING_TOO_MANY_CODES
from globalValues import MAX_HOST_PAIRING_DATA_SIZE
from globalValues import MAX_REFUSED_PAIRING_CODES
from globalValues import UNKNOWN_NETWORK_PORT
from classes.networks.hostPairings.hostPairing import *
from classes.tools.networkTools.networkDiscoveryTool import NetworkDiscoveryTool

"""basic values"""
BASIC_DESCRIPTION = "instance of host pairing receiver"
BASIC_CLASS_DESCRIPTION = "class used by a new computer for receive the secret key of the central computer"

class HostPairingReceiver(HostPairing):
    """
        class used by a new computer for receive the secret key of the central computer: it works in the background

            example:
                receiver = HostPairingReceiver(hostPairingName="homeAutomationEngine", readOnly=False)

                if receiver.start():
                    print(receiver.hostPairingCode)
                    receiver.wait()

                print(receiver.pairedHostName)

            the wait ends when:
                the secret key is received and saved
                too many bad codes were given
                nobody gave the code in time
                the stop method is called
            the code never works again after it: a new start gives a new one

            an existing secret key is never replaced: the files encrypted with it could not be read anymore

            heritage:
                MainClass
                HostPairing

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

                hostPairingName: str
                hostPairingPort: int
                secretKeyFilePath: str

                hostPairingAddress: str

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

                host pairing informations:
                    hostPairingName: name of this computer, shown on the other one (str)
                    hostPairingPort: port on which the new computer waits, used at the next start (int (0: the computer chooses a free port))
                    secretKeyFilePath: path of the secret key file of this computer, "" for the usual place, see SecretKeyTool (str)
                    hostPairingAddress: address of this computer on which the port is opened, used at the next start (str ("0.0.0.0": all the computers of the network))

                host pairing work informations (never saved):
                    hostPairingIsRunning: allow to know if the computer waits for the secret key (bool) (readonly)
                    hostPairingRefusedCodesCount: number of bad codes since the beginning of the pairing (int) (readonly)
                    hostPairingFailure: reason of the last failure, see the HOST_PAIRING values (str ("" if there is no failure)) (readonly)
                    pairedHostName: name of the other computer, when the pairing has succeeded (str ("" before)) (readonly)
                    hostPairingCode: code to type on the central computer (str ("" if the computer does not wait)) (readonly)
                    hostPairingListenedPort: port really opened (int (UNKNOWN_NETWORK_PORT: the computer does not wait)) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HostPairingReceiver)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HostPairingReceiver)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HostPairingReceiver)

                check methods:
                    check_hostPairingAddress_conformity: method used for check the conformity of the hostPairingAddress attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                host pairing manipulation methods:
                    start: method used for create a code and wait for the secret key in the background (return: bool (False if it is not started))
                    stop: method used for stop to wait (return: bool (True if the wait is ended))
                    wait: method used for wait for the end of the pairing (return: bool (True if it is ended))

                background methods:
                    listen_central: method executed in the background, it waits for the central computer until the end of the pairing (return: None)
                    forget_code: method used at the end of a pairing for close the port and forget the code (return: None)
                    answer_central: method used for do all the steps of a pairing with a computer which connects (return: str (reason of the failure, "" if the secret key is saved))
                    receive_secret_key: method used by answer_central for receive and save the secret key (return: str (reason of the failure, "" if it is saved))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)
    """

    def __init__(self, hostPairingAddress: str = ALL_NETWORK_ADDRESSES, hostPairingName: str = "", hostPairingPort: int = HOST_PAIRING_PORT, secretKeyFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "HostPairingReceiver", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HostPairingReceiver", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            HostPairing.__init__(self,
                                 hostPairingName=hostPairingName,
                                 hostPairingPort=hostPairingPort,
                                 secretKeyFilePath=secretKeyFilePath,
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

            if NetworkTool.check_address_conformity(hostPairingAddress) == False:
                raise TypeError("hostPairingAddress must be an ip address")

            self._hostPairingAddress = hostPairingAddress

            # work of the pairing: never saved
            self._hostPairingCode = ""
            self._hostPairingListenedPort = UNKNOWN_NETWORK_PORT
            self._listenThread = None

            # request read by the threads: they end when it is set
            self._stopRequest = threading.Event()

        except Exception as error:
            raise error

    ###Properties###
    @property
    def hostPairingAddress(self):
        return self._hostPairingAddress

    @hostPairingAddress.setter
    def hostPairingAddress(self, value):
        if self.readOnly == False:
            if NetworkTool.check_address_conformity(value):
                self._hostPairingAddress = value
                self.update_update_informations()
            else:
                raise TypeError("hostPairingAddress must be an ip address")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostPairingIsRunning(self):
        # the code is forgotten at the end of the wait
        return self._hostPairingCode != ""

    @hostPairingIsRunning.setter
    def hostPairingIsRunning(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def hostPairingCode(self):
        return self._hostPairingCode

    @hostPairingCode.setter
    def hostPairingCode(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def hostPairingListenedPort(self):
        return self._hostPairingListenedPort

    @hostPairingListenedPort.setter
    def hostPairingListenedPort(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_hostPairingAddress_conformity(self):
        """
            method used for check the hostPairingAddress attribute conformity

                return:
                    bool
        """
        hostPairingAddressIsConform = False

        if NetworkTool.check_address_conformity(self.hostPairingAddress):
            hostPairingAddressIsConform = True

        return hostPairingAddressIsConform

    def check_attributes_conformity(self):
        """
            method used for check all attributes conformity of the class

                return:
                    bool
        """
        attributesAreConform = False

        if HostPairing.check_attributes_conformity(self):
            if self.check_hostPairingAddress_conformity():
                attributesAreConform = True

        return attributesAreConform

    """host pairing manipulation methods"""
    def start(self, duration: float = HOST_PAIRING_DURATION):
        """
            method used for create a code and wait for the secret key in the background
            (duration: maximum duration of the wait in seconds, the code does not work anymore after it)

                return:
                    bool (False if it is not started: the reason is in hostPairingFailure and in the event)
        """
        success = False

        # the first central computer waits for the end of the method: "started" is always the first event
        with self._callLock:
            failure = ""

            if self.readOnly:
                failure = HOST_PAIRING_LOCKED

            elif self.hostPairingIsRunning:
                failure = HOST_PAIRING_ALREADY_STARTED

            elif self.hostPairingName == "":
                failure = HOST_PAIRING_NO_NAME

            elif NetworkTool.check_timeout_conformity(duration) == False:
                failure = HOST_PAIRING_NOT_CONFORM

            elif os.path.lexists(self.get_used_secret_key_file_path()):
                failure = HOST_PAIRING_KEY_EXISTS

            else:
                listener = NetworkTool.start_listening(self.hostPairingPort, self.hostPairingAddress)

                if listener is None:
                    failure = HOST_PAIRING_PORT_NOT_OPENED
                else:
                    self._hostPairingCode = HostPairingTool.create_pairing_code()
                    self._hostPairingListenedPort = NetworkTool.get_local_port(listener)
                    self._hostPairingRefusedCodesCount = 0
                    self._pairedHostName = ""

                    # a new request for each start: the old one asked the end
                    self._stopRequest = threading.Event()

                    try:
                        # an address of the computer itself is not visible from the network: nothing to announce
                        if NetworkDiscoveryTool.is_local_address(self.hostPairingAddress) == False:
                            threading.Thread(target=HostPairingTool.repeat_waiting_announcements, args=(self.hostPairingName, self._hostPairingListenedPort, self.hostPairingAddress, self._stopRequest), daemon=True).start()

                        # daemon: the program can end without waiting for the pairing
                        self._listenThread = threading.Thread(target=self.listen_central, args=(listener, self._stopRequest, duration), daemon=True)
                        self._listenThread.start()
                    except Exception as error:
                        # the computer has no more resources for a new thread
                        self.forget_code(listener, self._stopRequest)
                        failure = type(error).__name__

            # a second start never changes the result of the pairing in progress
            if failure != HOST_PAIRING_ALREADY_STARTED:
                self._hostPairingFailure = failure

            if failure == "":
                success = True
                self.emit_host_pairing_event("started")
            else:
                self.emit_host_pairing_event("failedStart", failure)

        return success

    def stop(self, timeout: float = HOST_PAIRING_STOP_TIMEOUT):
        """
            method used for stop to wait: the code does not work anymore, a pairing in progress is finished before
            (timeout: maximum duration in seconds given to the pairing in progress)

                return:
                    bool (True if the wait is ended, False if the class is locked, not started, or if the pairing in progress is too long)
        """
        success = False

        if self.readOnly == False and self.hostPairingIsRunning and NetworkTool.check_timeout_conformity(timeout):
            self._stopRequest.set()

            # called by on_event: the pairing can not wait for its own end, it ends just after
            if self._listenThread is threading.current_thread():
                success = True
            else:
                success = self.wait(timeout)

            if success == False:
                self.emit_host_pairing_event("failedStop")

        return success

    def wait(self, timeout: float = None):
        """
            method used for wait for the end of the pairing
            (timeout: maximum duration in seconds, None for wait until the end)

                return:
                    bool (True if the pairing is ended)
        """
        if timeout is None or NetworkTool.check_timeout_conformity(timeout):
            limit = None

            if timeout is not None:
                limit = time.monotonic() + timeout

            listenThread = self._listenThread

            # short waits: Ctrl + C is seen by all the systems. The last event is also waited
            while (listenThread is not None and listenThread is not threading.current_thread() and listenThread.is_alive()
                   and (limit is None or time.monotonic() < limit)):
                listenThread.join(HOST_PAIRING_LISTEN_INTERVAL)

        return self.hostPairingIsRunning == False

    """background methods"""
    def listen_central(self, listener: socket.socket, stopRequest: threading.Event, duration: float):
        """
            method executed in the background: it waits for the central computer until the end of the pairing

                return:
                    None
        """
        # monotonic: clock which never goes back, even if the hour of the computer is changed
        limit = time.monotonic() + duration
        isPaired = False
        reason = ""

        while isPaired == False and reason == "" and stopRequest.is_set() == False:
            connection = NetworkTool.accept_connection(listener, HOST_PAIRING_LISTEN_INTERVAL)

            if connection is not None:
                failure = HOST_PAIRING_NO_ANSWER

                try:
                    failure = self.answer_central(connection)
                except Exception as error:
                    # a computer which sends anything never stops the wait of the good one
                    failure = type(error).__name__

                NetworkTool.close_connection(connection)

                if failure == "":
                    isPaired = True

                elif failure == HOST_PAIRING_CODE_REFUSED:
                    self._hostPairingRefusedCodesCount += 1
                    self.emit_host_pairing_event("codeRefused", failure)

                else:
                    self.emit_host_pairing_event("failedPair", failure)

                if self.hostPairingRefusedCodesCount >= MAX_REFUSED_PAIRING_CODES:
                    reason = HOST_PAIRING_TOO_MANY_CODES

            if isPaired == False and reason == "" and time.monotonic() >= limit:
                reason = HOST_PAIRING_TOO_LONG

        # before the last events: a program which receives them sees that the pairing is ended
        self._hostPairingFailure = reason
        self.forget_code(listener, stopRequest)

        if isPaired:
            self.emit_host_pairing_event("paired", hostName=self.pairedHostName)

        self.emit_host_pairing_event("stopped", reason)

    def forget_code(self, listener: socket.socket, stopRequest: threading.Event):
        """
            method used at the end of a pairing: the code does not work anymore, the port is closed and the announcements end

                return:
                    None
        """
        stopRequest.set()
        NetworkTool.close_connection(listener)
        self._hostPairingListenedPort = UNKNOWN_NETWORK_PORT
        self._hostPairingCode = ""

    def answer_central(self, connection: socket.socket):
        """
            method used for do all the steps of a pairing with a computer which connects
            (this computer proves that it knows the code only after the other one: a stranger learns nothing)

                return:
                    str (reason of the failure, "" if the secret key is saved)
        """
        failure = HOST_PAIRING_NO_ANSWER
        centralPublicKey = HostPairingTool.read_hello(NetworkTool.receive_data(connection, HOST_PAIRING_TIMEOUT, MAX_HOST_PAIRING_DATA_SIZE))

        if centralPublicKey != b"":
            # new private key for each connection: two pairings never have the same key
            privateKey = HostPairingTool.create_private_key()
            publicKey = HostPairingTool.get_public_key(privateKey)

            if NetworkTool.send_data(connection, HostPairingTool.create_hello(publicKey)):
                data = NetworkTool.receive_data(connection, HOST_PAIRING_TIMEOUT, MAX_HOST_PAIRING_DATA_SIZE)

                # a computer which leaves without giving a code has not tried one
                if data is not None:
                    pairingKey = HostPairingTool.create_pairing_key(privateKey, publicKey, centralPublicKey, self.hostPairingCode)
                    content = HostPairingTool.read_step(data, HOST_PAIRING_STEP_CENTRAL, pairingKey)

                    if content is None:
                        failure = HOST_PAIRING_CODE_REFUSED
                        NetworkTool.send_data(connection, HOST_PAIRING_REFUSED_ANSWER)

                    elif self.check_name_conformity(content.get("name")):
                        if NetworkTool.send_data(connection, HostPairingTool.create_step(HOST_PAIRING_STEP_NEW_HOST, pairingKey, {"name": self.hostPairingName})):
                            failure = self.receive_secret_key(connection, pairingKey)

                            if failure == "":
                                self._pairedHostName = content["name"]

        return failure

    def receive_secret_key(self, connection: socket.socket, pairingKey: str):
        """
            method used by answer_central for receive the secret key, save it and confirm it
            (if the confirmation is lost, the pairing has succeeded anyway: the secret key is saved)

                return:
                    str (reason of the failure, "" if it is saved)
        """
        failure = HOST_PAIRING_NO_ANSWER
        content = HostPairingTool.read_step(NetworkTool.receive_data(connection, HOST_PAIRING_TIMEOUT, MAX_HOST_PAIRING_DATA_SIZE), HOST_PAIRING_STEP_SECRET_KEY, pairingKey)

        if content is not None:
            secretKey = content.get("secretKey")

            # overwrite stays False: a secret key created during the wait is not replaced
            if SecretKeyTool.save_secret_key(secretKey, self.get_used_secret_key_file_path()):
                failure = ""
                NetworkTool.send_data(connection, HostPairingTool.create_step(HOST_PAIRING_STEP_SAVED, pairingKey, {"fingerprint": SecretKeyTool.get_secret_key_fingerprint(secretKey)}))
            else:
                failure = HOST_PAIRING_KEY_NOT_SAVED
                NetworkTool.send_data(connection, HostPairingTool.create_step(HOST_PAIRING_STEP_NOT_SAVED, pairingKey))

        return failure

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (the new values are used at the next start)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "hostPairingAddress":
                        self.hostPairingAddress = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if HostPairing.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (the work of the pairing and its code are not given: only its settings are saved)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = HostPairing.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'hostPairingAddress': self.hostPairingAddress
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
                    self.hostPairingAddress = data['hostPairingAddress']

                    if HostPairing.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success
