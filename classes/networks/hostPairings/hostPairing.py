"""extra import"""
import threading

"""core imports"""
from globalValues import HOST_PAIRING_PORT
from globalValues import MAX_NETWORK_NAME_LENGTH
from classes.mainClass import *
from classes.events.event import Event
# used by the daughters
from classes.tools.networkTools.hostPairingTool import HostPairingTool
from classes.tools.networkTools.networkTool import NetworkTool
from classes.tools.secretKeyTools.secretKeyTool import SecretKeyTool

"""basic values"""
BASIC_DESCRIPTION = "instance of host pairing"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a host pairing"

class HostPairing(MainClass):
    """
        class contained all basic information/functionality of a host pairing: the sending of the secret key to a new computer

            two daughters, one for each computer:
                HostPairingReceiver: on the new computer. It shows a code, then it waits for the secret key
                HostPairingSender: on the central computer. It finds the new computers, and it sends the secret key to the one which has the good code

            steps of a pairing:
                1. the two computers exchange public keys, and create a key from them and from the code
                2. the central computer proves that it knows the code, then the new computer does it too
                3. only then, the central computer sends the secret key, encrypted
                4. the new computer saves it and confirms it with its fingerprint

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
                    hostPairingPort: port on which the new computer waits (int)
                    secretKeyFilePath: path of the secret key file of this computer, "" for the usual place, see SecretKeyTool (str)

                host pairing work informations (never saved):
                    hostPairingIsRunning: allow to know if a pairing is waiting or in progress (bool) (readonly)
                    hostPairingRefusedCodesCount: number of bad codes since the beginning of the pairing (int) (readonly)
                    hostPairingFailure: reason of the last failure, see the HOST_PAIRING values (str ("" if there is no failure)) (readonly)
                    pairedHostName: name of the other computer, when the pairing has succeeded (str ("" before)) (readonly)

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
                    check_name_conformity: method used for check if a value can be the name of a computer (return: bool)
                    check_pairing_port_conformity: method used for check if a value can be the port of a pairing, 0 is accepted (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HostPairing)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HostPairing)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HostPairing)

                check methods:
                    check_hostPairingName_conformity: method used for check the conformity of the hostPairingName attribute (return: bool)
                    check_hostPairingPort_conformity: method used for check the conformity of the hostPairingPort attribute (return: bool)
                    check_secretKeyFilePath_conformity: method used for check the conformity of the secretKeyFilePath attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                secret key methods:
                    get_used_secret_key_file_path: method used for get the path of the secret key file, even if secretKeyFilePath is "" (return: str)
                    get_secret_key_fingerprint: method used for get the fingerprint of the secret key of this computer, to compare on the two screens (return: str ("" if there is no key))

                methods written again by the daughters and the mods:
                    on_event: method called for each event of the pairing (return: None)
                    get_event_classes: method used for get the classes of the events of the pairing (return: dict)

                event methods:
                    emit_event: method used for give an event to on_event (return: bool (False if on_event is not called or failed))
                    emit_host_pairing_event: method used for create an event about the pairing and emit it (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (the code and the secret key are never in the saved data, in the texts or in the events)
    """

    def __init__(self, hostPairingName: str = "", hostPairingPort: int = HOST_PAIRING_PORT, secretKeyFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "HostPairing", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HostPairing", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if (hostPairingName == "" or self.check_name_conformity(hostPairingName)) == False:
                raise TypeError("hostPairingName must be a short text without invisible character")

            if self.check_pairing_port_conformity(hostPairingPort) == False:
                raise TypeError("hostPairingPort must be a number from 0 to 65535")

            if self.check_attribute_type_conformity(secretKeyFilePath, str) == False:
                raise TypeError("secretKeyFilePath must be str")

            self._hostPairingName = hostPairingName
            self._hostPairingPort = hostPairingPort
            self._secretKeyFilePath = secretKeyFilePath

            # work of the pairing: never saved
            self._hostPairingRefusedCodesCount = 0
            self._hostPairingFailure = ""
            self._pairedHostName = ""

            # lock of on_event: it is called one time after the other, never at the same time
            self._callLock = threading.RLock()
            self._eventInProgress = False

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a computer: a text of 1 to 100 visible characters
            (the names are shown in the terminal: an invisible character could change what the user reads)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if 0 < len(name) <= MAX_NETWORK_NAME_LENGTH and name.isprintable() and name.strip() == name:
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_pairing_port_conformity(port):
        """
            method used for check if a value can be the port of a pairing: a number from 1 to 65535, or 0 for let the computer choose a free port
            (True and False are refused: python takes them for 1 and 0)

                return:
                    bool
        """
        portIsConform = NetworkTool.check_port_conformity(port)

        if MainClass.check_attribute_type_conformity(port, int) and MainClass.check_attribute_type_conformity(port, bool) == False:
            if port == 0:
                portIsConform = True

        return portIsConform

    ###Properties###
    @property
    def hostPairingName(self):
        return self._hostPairingName

    @hostPairingName.setter
    def hostPairingName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._hostPairingName = value
                self.update_update_informations()
            else:
                raise TypeError("hostPairingName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostPairingPort(self):
        return self._hostPairingPort

    @hostPairingPort.setter
    def hostPairingPort(self, value):
        if self.readOnly == False:
            if self.check_pairing_port_conformity(value):
                self._hostPairingPort = value
                self.update_update_informations()
            else:
                raise TypeError("hostPairingPort must be a number from 0 to 65535")
        else:
            raise PermissionError("readOnly class")

    @property
    def secretKeyFilePath(self):
        return self._secretKeyFilePath

    @secretKeyFilePath.setter
    def secretKeyFilePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._secretKeyFilePath = value
                self.update_update_informations()
            else:
                raise TypeError("secretKeyFilePath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostPairingIsRunning(self):
        # written again by the daughters
        return False

    @hostPairingIsRunning.setter
    def hostPairingIsRunning(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def hostPairingRefusedCodesCount(self):
        return self._hostPairingRefusedCodesCount

    @hostPairingRefusedCodesCount.setter
    def hostPairingRefusedCodesCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def hostPairingFailure(self):
        return self._hostPairingFailure

    @hostPairingFailure.setter
    def hostPairingFailure(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def pairedHostName(self):
        return self._pairedHostName

    @pairedHostName.setter
    def pairedHostName(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_hostPairingName_conformity(self):
        """
            method used for check the hostPairingName attribute conformity

                return:
                    bool
        """
        hostPairingNameIsConform = False

        if self.hostPairingName == "" or self.check_name_conformity(self.hostPairingName):
            hostPairingNameIsConform = True

        return hostPairingNameIsConform

    def check_hostPairingPort_conformity(self):
        """
            method used for check the hostPairingPort attribute conformity

                return:
                    bool
        """
        hostPairingPortIsConform = False

        if self.check_pairing_port_conformity(self.hostPairingPort):
            hostPairingPortIsConform = True

        return hostPairingPortIsConform

    def check_secretKeyFilePath_conformity(self):
        """
            method used for check the secretKeyFilePath attribute conformity

                return:
                    bool
        """
        secretKeyFilePathIsConform = False

        if self.check_attribute_type_conformity(self.secretKeyFilePath, str):
            secretKeyFilePathIsConform = True

        return secretKeyFilePathIsConform

    def check_attributes_conformity(self):
        """
            method used for check all attributes conformity of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if self.check_hostPairingName_conformity() and self.check_hostPairingPort_conformity() and self.check_secretKeyFilePath_conformity():
                attributesAreConform = True

        return attributesAreConform

    """secret key methods"""
    def get_used_secret_key_file_path(self):
        """
            method used for get the path of the secret key file: secretKeyFilePath, or the usual place if it is ""

                return:
                    str ("" if the home folder is unknown)
        """
        filePath = self.secretKeyFilePath

        if filePath == "":
            filePath = SecretKeyTool.get_secret_key_file_path()

        return filePath

    def get_secret_key_fingerprint(self):
        """
            method used for get the fingerprint of the secret key of this computer: the two computers must show the same one after the pairing

                return:
                    str ("" if there is no conform secret key)
        """
        return SecretKeyTool.get_secret_key_fingerprint(SecretKeyTool.read_secret_key(self.get_used_secret_key_file_path()))

    """methods written again by the daughters and the mods"""
    def on_event(self, event: Event):
        """
            method called for each event of the pairing: by default it does nothing

                example:
                    class MyReceiver(HostPairingReceiver):
                        def on_event(self, event):
                            print(event.event)

                return:
                    None
        """
        pass

    def get_event_classes(self):
        """
            method used for get the classes of the events of the pairing: written again by a daughter which has its own events
            (imported here and not at the beginning of the file: these events import the class HostPairing)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPaired import HostPaired
        from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPairingStarted import HostPairingStarted
        from classes.events.hostPairingEvents.hostPairingOperationEvents.hostPairingStopped import HostPairingStopped
        from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.failedPairHost import FailedPairHost
        from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.failedStartHostPairing import FailedStartHostPairing
        from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.failedStopHostPairing import FailedStopHostPairing
        from classes.events.errors.hostPairingErrors.hostPairingOperationErrors.hostPairingCodeRefused import HostPairingCodeRefused

        return {
            "started": HostPairingStarted,
            "stopped": HostPairingStopped,
            "paired": HostPaired,
            "failedStart": FailedStartHostPairing,
            "failedStop": FailedStopHostPairing,
            "failedPair": FailedPairHost,
            "codeRefused": HostPairingCodeRefused
        }

    """event methods"""
    def emit_event(self, event: Event):
        """
            method used for give an event to on_event
                - an error in the on_event of a mod never stops the pairing
                - an event created by the work of on_event is not given: on_event would call itself without end

                return:
                    bool (False if on_event is not called or failed)
        """
        success = False

        with self._callLock:
            if self._eventInProgress == False:
                self._eventInProgress = True

                try:
                    self.on_event(event)
                    success = True
                except Exception as error:
                    success = False

                self._eventInProgress = False

        return success

    def emit_host_pairing_event(self, operation: str, subEvent: str = "", hostName: str = ""):
        """
            method used for create an event about the pairing and emit it
                - operation: key of get_event_classes, example: "started"
                - hostName: name of the other computer, "" if it is not known

                return:
                    bool
        """
        event = self.get_event_classes()[operation](pairedHostName=hostName, subEvent=subEvent, sourceName=self.sourceName, readOnly=False)
        event.set_target_from_hostPairing(self)

        return self.emit_event(event)

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored
            (the new values are used at the next pairing)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "hostPairingName":
                        self.hostPairingName = updateData[key]
                        success = True

                    elif key == "hostPairingPort":
                        self.hostPairingPort = updateData[key]
                        success = True

                    elif key == "secretKeyFilePath":
                        self.secretKeyFilePath = updateData[key]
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
            (the work of the pairing, its code and the secret key are not given: only its settings are saved)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'hostPairingName': self.hostPairingName,
                    'hostPairingPort': self.hostPairingPort,
                    'secretKeyFilePath': self.secretKeyFilePath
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
                    self.hostPairingName = data['hostPairingName']
                    self.hostPairingPort = data['hostPairingPort']
                    self.secretKeyFilePath = data['secretKeyFilePath']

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
            (the code and the secret key are not written)

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                hostPairingName: {self.hostPairingName}\n\
                hostPairingPort: {self.hostPairingPort}\n\
                secretKeyFilePath: {self.secretKeyFilePath}\n\
                hostPairingIsRunning: {self.hostPairingIsRunning}\n")
        else:
            return NOT_CONFORM_TEXT
