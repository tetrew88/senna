"""extra import"""
import socket

"""core imports"""
from globalValues import HOST_PAIRING_ALREADY_STARTED
from globalValues import HOST_PAIRING_BAD_CODE
from globalValues import HOST_PAIRING_CODE_REFUSED
from globalValues import HOST_PAIRING_KEY_MISSING
from globalValues import HOST_PAIRING_KEY_NOT_SAVED
from globalValues import HOST_PAIRING_LOCKED
from globalValues import HOST_PAIRING_NO_ANSWER
from globalValues import HOST_PAIRING_NO_NAME
from globalValues import HOST_PAIRING_NOT_CONFIRMED
from globalValues import HOST_PAIRING_NOT_CONFORM
from globalValues import HOST_PAIRING_REFUSED_ANSWER
from globalValues import HOST_PAIRING_STEP_CENTRAL
from globalValues import HOST_PAIRING_STEP_NEW_HOST
from globalValues import HOST_PAIRING_STEP_NOT_SAVED
from globalValues import HOST_PAIRING_STEP_SAVED
from globalValues import HOST_PAIRING_STEP_SECRET_KEY
from globalValues import HOST_PAIRING_TIMEOUT
from globalValues import HOST_PAIRING_UNREACHABLE
from globalValues import MAX_HOST_PAIRING_DATA_SIZE
from globalValues import NETWORK_DISCOVERY_DURATION
from classes.networks.hostPairings.hostPairing import *

"""basic values"""
BASIC_DESCRIPTION = "instance of host pairing sender"
BASIC_CLASS_DESCRIPTION = "class used by the central computer for send the secret key to a new computer"

class HostPairingSender(HostPairing):
    """
        class used by the central computer for send the secret key to a new computer

            example:
                sender = HostPairingSender(hostPairingName="homeAutomationSystem", readOnly=False)

                for host in sender.find_waiting_hosts():
                    print(host.hostName, host.hostAddress)

                if sender.pair_host(host.hostAddress, "K7QF-M2XA-9TRW", host.hostPort) == False:
                    print(sender.hostPairingFailure)

            the code is read by the user on the screen of the new computer: it proves that the secret key goes to the good one
            the secret key is sent only after this proof: a computer which pretends to be the new one receives nothing useful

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
                    hostPairingPort: port tried on a new computer if pair_host does not receive another one (int)
                    secretKeyFilePath: path of the secret key file of this computer, "" for the usual place, see SecretKeyTool (str)

                host pairing work informations (never saved):
                    hostPairingIsRunning: allow to know if a pairing is in progress (bool) (readonly)
                    hostPairingRefusedCodesCount: number of bad codes since the last success (int) (readonly)
                    hostPairingFailure: reason of the last failure, see the HOST_PAIRING values (str ("" if there is no failure)) (readonly)
                    pairedHostName: name of the last computer paired with success (str ("" before)) (readonly)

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
                    find_waiting_hosts: method used for find the new computers which wait for the secret key (return: list of SennaHost)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HostPairingSender)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HostPairingSender)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HostPairingSender)

                host pairing manipulation methods:
                    pair_host: method used for send the secret key to a new computer (return: bool)
                    speak_to_new_host: method used by pair_host for do all the steps of the pairing (return: dict ({"failure": str ("" if it succeeds), "name": str}))
                    send_secret_key: method used by speak_to_new_host for send the secret key and wait for its confirmation (return: str (reason of the failure, "" if it is saved))
    """

    def __init__(self, hostPairingName: str = "", hostPairingPort: int = HOST_PAIRING_PORT, secretKeyFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "HostPairingSender", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HostPairingSender", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # lock of the pairing: only one at the same time
            self._pairingLock = threading.Lock()

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def find_waiting_hosts(duration: float = NETWORK_DISCOVERY_DURATION):
        """
            method used for find the new computers which wait for the secret key, see HostPairingTool.find_waiting_hosts
            (anybody can send a false announcement: only the code proves that a computer is the good one)

                return:
                    list of SennaHost (in alphabetical order, [] if nothing is found)
        """
        return HostPairingTool.find_waiting_hosts(duration)

    ###Properties###
    @property
    def hostPairingIsRunning(self):
        return self._pairingLock.locked()

    @hostPairingIsRunning.setter
    def hostPairingIsRunning(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """host pairing manipulation methods"""
    def pair_host(self, address: str, code: str, port: int = None):
        """
            method used for send the secret key to a new computer: the method waits for the end of the pairing
                - address: address of the new computer, given by find_waiting_hosts or read on its screen
                - code: code shown by the new computer
                - port: port of the new computer, None for hostPairingPort

                return:
                    bool (False if it fails: the reason is in hostPairingFailure and in the event)
        """
        failure = ""
        name = ""

        if port is None:
            port = self.hostPairingPort

        if self.readOnly:
            failure = HOST_PAIRING_LOCKED

        elif self._pairingLock.acquire(blocking=False) == False:
            failure = HOST_PAIRING_ALREADY_STARTED

        else:
            try:
                secretKey = SecretKeyTool.read_secret_key(self.get_used_secret_key_file_path())

                if self.hostPairingName == "":
                    failure = HOST_PAIRING_NO_NAME

                elif secretKey == "":
                    failure = HOST_PAIRING_KEY_MISSING

                elif HostPairingTool.check_pairing_code_conformity(code) == False:
                    failure = HOST_PAIRING_BAD_CODE

                elif NetworkTool.check_address_conformity(address) == False or NetworkTool.check_port_conformity(port) == False:
                    failure = HOST_PAIRING_NOT_CONFORM

                else:
                    connection = NetworkTool.open_connection(address, port)

                    if connection is None:
                        failure = HOST_PAIRING_UNREACHABLE
                    else:
                        try:
                            result = self.speak_to_new_host(connection, code, secretKey)
                            failure = result["failure"]
                            name = result["name"]
                        finally:
                            NetworkTool.close_connection(connection)
            except Exception as error:
                failure = type(error).__name__
            finally:
                self._pairingLock.release()

        # a second call never changes the result of the pairing in progress
        if failure != HOST_PAIRING_ALREADY_STARTED:
            self._hostPairingFailure = failure

        if failure == "":
            self._pairedHostName = name
            self._hostPairingRefusedCodesCount = 0
            self.emit_host_pairing_event("paired", hostName=name)

        elif failure == HOST_PAIRING_CODE_REFUSED:
            self._hostPairingRefusedCodesCount += 1
            self.emit_host_pairing_event("codeRefused", failure)

        else:
            self.emit_host_pairing_event("failedPair", failure, name)

        return failure == ""

    def speak_to_new_host(self, connection: socket.socket, code: str, secretKey: str):
        """
            method used by pair_host for do all the steps of the pairing

                return:
                    dict ({"failure": str (reason of the failure, "" if it succeeds), "name": str (name of the new computer, "" if it is not proved)})
        """
        failure = HOST_PAIRING_NO_ANSWER
        name = ""
        privateKey = HostPairingTool.create_private_key()
        publicKey = HostPairingTool.get_public_key(privateKey)

        if NetworkTool.send_data(connection, HostPairingTool.create_hello(publicKey)):
            newHostPublicKey = HostPairingTool.read_hello(NetworkTool.receive_data(connection, HOST_PAIRING_TIMEOUT, MAX_HOST_PAIRING_DATA_SIZE))
            pairingKey = HostPairingTool.create_pairing_key(privateKey, newHostPublicKey, publicKey, code)

            # "" if the other computer gave a bad public key
            if pairingKey != "" and NetworkTool.send_data(connection, HostPairingTool.create_step(HOST_PAIRING_STEP_CENTRAL, pairingKey, {"name": self.hostPairingName})):
                data = NetworkTool.receive_data(connection, HOST_PAIRING_TIMEOUT, MAX_HOST_PAIRING_DATA_SIZE)
                content = HostPairingTool.read_step(data, HOST_PAIRING_STEP_NEW_HOST, pairingKey)

                if content is not None and self.check_name_conformity(content.get("name")):
                    # the other computer knows the code: it is the good one
                    name = content["name"]
                    failure = self.send_secret_key(connection, pairingKey, secretKey)

                elif data == HOST_PAIRING_REFUSED_ANSWER:
                    failure = HOST_PAIRING_CODE_REFUSED

        return {"failure": failure, "name": name}

    def send_secret_key(self, connection: socket.socket, pairingKey: str, secretKey: str):
        """
            method used by speak_to_new_host for send the secret key and wait for its confirmation

                return:
                    str (reason of the failure, "" if the secret key is saved by the new computer)
        """
        failure = HOST_PAIRING_NO_ANSWER

        if NetworkTool.send_data(connection, HostPairingTool.create_step(HOST_PAIRING_STEP_SECRET_KEY, pairingKey, {"secretKey": secretKey})):
            data = NetworkTool.receive_data(connection, HOST_PAIRING_TIMEOUT, MAX_HOST_PAIRING_DATA_SIZE)
            content = HostPairingTool.read_step(data, HOST_PAIRING_STEP_SAVED, pairingKey)

            if content is not None and content.get("fingerprint") == SecretKeyTool.get_secret_key_fingerprint(secretKey):
                failure = ""

            elif HostPairingTool.read_step(data, HOST_PAIRING_STEP_NOT_SAVED, pairingKey) is not None:
                failure = HOST_PAIRING_KEY_NOT_SAVED

            else:
                failure = HOST_PAIRING_NOT_CONFIRMED

        return failure
