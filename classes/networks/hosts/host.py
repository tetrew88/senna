"""extra import"""
import math
from datetime import datetime, timezone

"""core imports"""
from globalValues import UNKNOWN_NETWORK_PORT
from globalValues import UNKNOWN_RESPONSE_TIME
from globalValues import MAX_NETWORK_NAME_LENGTH
from globalValues import HOST_UNKNOWN
from globalValues import HOST_STATES
from classes.mainClass import *
from classes.tools.networkTools.networkTool import NetworkTool

"""basic values"""
BASIC_DESCRIPTION = "instance of host"
BASIC_CLASS_DESCRIPTION = "class which keeps the informations of a computer watched by a network monitor"

class Host(MainClass):
    """
        class which keeps the informations of a computer watched by a network monitor:
        the NetworkMonitor creates one for each computer given to add_host, and updates it at each check

            (a computer does not need senna: an internet box, a NAS, a printer or a web site can be watched)

            difference with ServerClient:
                ServerClient: program which uses senna and connects itself to the server
                Host: any computer, senna goes to see if it answers

            daughters, created by NetworkDiscoveryTool when it finds the computers of the network:
                SennaHost: a program which uses senna
                ExternalHost: another computer (internet box, television, phone...)

            example:
                host = monitor.get_host("nas")

                if host is not None and host.hostState == HOST_UNREACHABLE:
                    print(host.hostLastResponseDatetime)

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

                hostName: str
                hostAddress: str
                hostPort: int
                hostState: str
                hostConnectionState: str
                hostResponseTime: int or float (in seconds)
                hostLastResponseDatetime: datetime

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

                host informations:
                    hostName: name chosen for the computer, "" if it is unknown (str)
                    hostAddress: name or ip address of the computer on the network, "" if it is unknown, it is never written in an event (str)
                    hostPort: port of the program which must answer (int (UNKNOWN_NETWORK_PORT: unknown))
                    hostState: state of the computer, decided by the network monitor (str (HOST_UNKNOWN, HOST_REACHABLE, HOST_SLOW, HOST_UNREACHABLE))
                    hostConnectionState: result of the last check, see get_host_state of NetworkTool (str ("": never checked))
                    hostResponseTime: response time of the last check, in seconds (float (UNKNOWN_RESPONSE_TIME: unknown))
                    hostLastResponseDatetime: datetime of the last answer of the computer, in UTC (datetime (None: it never answered))
                    hostLastResponseDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str ("": it never answered)) (readonly)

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
                    check_name_conformity: method used for check if a value can be the name of a computer: a short text without invisible character (return: bool)
                    check_response_time_conformity: method used for check if a value can be a response time, in seconds (return: bool)
                    convert_host_datetime: method used for convert a datetime of the host in UTC (return: datetime (None if the datetime is unknown))
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event (return: list(str))
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__ (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Host)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Host)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Host)

                check methods:
                    check_hostName_conformity: method used for check the conformity of the hostName attribute (return: bool)
                    check_hostAddress_conformity: method used for check the conformity of the hostAddress attribute (return: bool)
                    check_hostPort_conformity: method used for check the conformity of the hostPort attribute (return: bool)
                    check_hostState_conformity: method used for check the conformity of the hostState attribute (return: bool)
                    check_hostConnectionState_conformity: method used for check the conformity of the hostConnectionState attribute (return: bool)
                    check_hostResponseTime_conformity: method used for check the conformity of the hostResponseTime attribute (return: bool)
                    check_hostLastResponseDatetime_conformity: method used for check the conformity of the hostLastResponseDatetime attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                response methods (called by the NetworkMonitor):
                    set_response: method used for note that the computer has answered, now (return: bool (False if the class is locked or if a value is not conform))
                    set_no_response: method used for note that the computer has not answered (return: bool (False if the class is locked or if a value is not conform))

                restore methods:
                    restore_informations: method used for restore the saved datetime of the host, called by __init_from_dict__ (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (a locked class does not change anymore: it does not follow the checks, get_host_state of NetworkMonitor always does)
    """

    def __init__(self, hostName: str = "", hostAddress: str = "", hostPort: int = UNKNOWN_NETWORK_PORT, hostState: str = HOST_UNKNOWN, hostConnectionState: str = "", hostResponseTime: float = UNKNOWN_RESPONSE_TIME, hostLastResponseDatetime: datetime = None, id: int = 0, readOnly: bool = True, classType: str = "Host", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Host", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if (hostName == "" or self.check_name_conformity(hostName)) == False:
                raise TypeError("hostName must be a short text without invisible character")

            if (hostAddress == "" or NetworkTool.check_host_conformity(hostAddress)) == False:
                raise TypeError("hostAddress must be the name or the ip address of a computer")

            if (hostPort == UNKNOWN_NETWORK_PORT or NetworkTool.check_port_conformity(hostPort)) == False:
                raise TypeError("hostPort must be a port, from 1 to 65535")

            if (self.check_attribute_type_conformity(hostState, str) and hostState in HOST_STATES) == False:
                raise TypeError("hostState must be a value of HOST_STATES")

            if self.check_attribute_type_conformity(hostConnectionState, str) == False:
                raise TypeError("hostConnectionState must be str")

            if self.check_response_time_conformity(hostResponseTime) == False:
                raise TypeError("hostResponseTime must be a number of seconds, or UNKNOWN_RESPONSE_TIME")

            if (hostLastResponseDatetime is None or self.check_attribute_type_conformity(hostLastResponseDatetime, datetime)) == False:
                raise TypeError("hostLastResponseDatetime must be datetime or None")

            self._hostName = hostName
            self._hostAddress = hostAddress
            self._hostPort = hostPort
            self._hostState = hostState
            self._hostConnectionState = hostConnectionState
            self._hostResponseTime = float(hostResponseTime)
            self._hostLastResponseDatetime = self.convert_host_datetime(hostLastResponseDatetime)

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a computer: a short text without invisible character
            (the name is written in the logs: a line break could write a false line)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if name != "" and len(name) <= MAX_NETWORK_NAME_LENGTH and name == name.strip() and name.isprintable():
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_response_time_conformity(responseTime):
        """
            method used for check if a value can be a response time, in seconds: 0 or more, or UNKNOWN_RESPONSE_TIME
            (True and False are refused: python takes them for 1 and 0)

                return:
                    bool
        """
        responseTimeIsConform = False

        if MainClass.check_attribute_type_conformity(responseTime, (int, float)) and MainClass.check_attribute_type_conformity(responseTime, bool) == False:
            # isfinite: the infinite and "not a number" are refused
            if responseTime == UNKNOWN_RESPONSE_TIME or (responseTime >= 0 and math.isfinite(responseTime)):
                responseTimeIsConform = True

        return responseTimeIsConform

    @staticmethod
    def convert_host_datetime(value: datetime):
        """
            method used for convert a datetime of the host in UTC, a datetime without timezone is in the local time of the computer

                return:
                    datetime (None if the datetime is unknown)
        """
        utcDatetime = None

        if value is not None:
            utcDatetime = MainClass.get_utc_datetime(value)

            if utcDatetime is None:
                raise ValueError("hostLastResponseDatetime is out of the dates known by python")

        return utcDatetime

    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event
            (HostDiffChecked replaces their values. Written again by a daughter or a mod which has other private informations)

                return:
                    list(str)
        """
        return ["hostAddress"]

    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (the datetime can be unknown: its text is then empty, restore_informations reads it)

                return:
                    list(str)
        """
        return ["hostLastResponseDatetime"]

    ###Properties###
    @property
    def hostName(self):
        return self._hostName

    @hostName.setter
    def hostName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._hostName = value
                self.update_update_informations()
            else:
                raise TypeError("hostName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostAddress(self):
        return self._hostAddress

    @hostAddress.setter
    def hostAddress(self, value):
        if self.readOnly == False:
            if value == "" or NetworkTool.check_host_conformity(value):
                self._hostAddress = value
                self.update_update_informations()
            else:
                raise TypeError("hostAddress must be the name or the ip address of a computer")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostPort(self):
        return self._hostPort

    @hostPort.setter
    def hostPort(self, value):
        if self.readOnly == False:
            if value == UNKNOWN_NETWORK_PORT or NetworkTool.check_port_conformity(value):
                self._hostPort = value
                self.update_update_informations()
            else:
                raise TypeError("hostPort must be a port, from 1 to 65535")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostState(self):
        return self._hostState

    @hostState.setter
    def hostState(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str) and value in HOST_STATES:
                self._hostState = value
                self.update_update_informations()
            else:
                raise TypeError("hostState must be a value of HOST_STATES")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostConnectionState(self):
        return self._hostConnectionState

    @hostConnectionState.setter
    def hostConnectionState(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._hostConnectionState = value
                self.update_update_informations()
            else:
                raise TypeError("hostConnectionState must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostResponseTime(self):
        return self._hostResponseTime

    @hostResponseTime.setter
    def hostResponseTime(self, value):
        if self.readOnly == False:
            if self.check_response_time_conformity(value):
                self._hostResponseTime = float(value)
                self.update_update_informations()
            else:
                raise TypeError("hostResponseTime must be a number of seconds, or UNKNOWN_RESPONSE_TIME")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostLastResponseDatetime(self):
        return self._hostLastResponseDatetime

    @hostLastResponseDatetime.setter
    def hostLastResponseDatetime(self, value):
        if self.readOnly == False:
            if value is None or self.check_attribute_type_conformity(value, datetime):
                self._hostLastResponseDatetime = self.convert_host_datetime(value)
                self.update_update_informations()
            else:
                raise TypeError("hostLastResponseDatetime must be datetime or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def hostLastResponseDatetimeIsoFormat(self):
        isoFormat = ""

        if self.hostLastResponseDatetime is not None:
            isoFormat = self.hostLastResponseDatetime.isoformat()

        return isoFormat

    @hostLastResponseDatetimeIsoFormat.setter
    def hostLastResponseDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_hostName_conformity(self):
        """
            method used for check the hostName attribute conformity

                return:
                    bool
        """
        hostNameIsConform = False

        if self.hostName == "" or self.check_name_conformity(self.hostName):
            hostNameIsConform = True

        return hostNameIsConform

    def check_hostAddress_conformity(self):
        """
            method used for check the hostAddress attribute conformity

                return:
                    bool
        """
        hostAddressIsConform = False

        if self.hostAddress == "" or NetworkTool.check_host_conformity(self.hostAddress):
            hostAddressIsConform = True

        return hostAddressIsConform

    def check_hostPort_conformity(self):
        """
            method used for check the hostPort attribute conformity

                return:
                    bool
        """
        hostPortIsConform = False

        if self.hostPort == UNKNOWN_NETWORK_PORT or NetworkTool.check_port_conformity(self.hostPort):
            hostPortIsConform = True

        return hostPortIsConform

    def check_hostState_conformity(self):
        """
            method used for check the hostState attribute conformity

                return:
                    bool
        """
        hostStateIsConform = False

        if self.check_attribute_type_conformity(self.hostState, str) and self.hostState in HOST_STATES:
            hostStateIsConform = True

        return hostStateIsConform

    def check_hostConnectionState_conformity(self):
        """
            method used for check the hostConnectionState attribute conformity

                return:
                    bool
        """
        hostConnectionStateIsConform = False

        if self.check_attribute_type_conformity(self.hostConnectionState, str):
            hostConnectionStateIsConform = True

        return hostConnectionStateIsConform

    def check_hostResponseTime_conformity(self):
        """
            method used for check the hostResponseTime attribute conformity

                return:
                    bool
        """
        hostResponseTimeIsConform = False

        if self.check_attribute_type_conformity(self.hostResponseTime, float) and self.check_response_time_conformity(self.hostResponseTime):
            hostResponseTimeIsConform = True

        return hostResponseTimeIsConform

    def check_hostLastResponseDatetime_conformity(self):
        """
            method used for check the hostLastResponseDatetime attribute conformity

                return:
                    bool
        """
        hostLastResponseDatetimeIsConform = False

        if self.hostLastResponseDatetime is None or self.check_attribute_type_conformity(self.hostLastResponseDatetime, datetime):
            hostLastResponseDatetimeIsConform = True

        return hostLastResponseDatetimeIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_hostName_conformity()
                    and self.check_hostAddress_conformity()
                    and self.check_hostPort_conformity()
                    and self.check_hostState_conformity()
                    and self.check_hostConnectionState_conformity()
                    and self.check_hostResponseTime_conformity()
                    and self.check_hostLastResponseDatetime_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """response methods"""
    def set_response(self, connectionState: str, responseTime: float = UNKNOWN_RESPONSE_TIME):
        """
            method used for note that the computer has answered, now
                - connectionState: result of the check ("connected", or "refused" if the computer is on but its program does not listen)
                - responseTime: in seconds, UNKNOWN_RESPONSE_TIME if it is unknown

                return:
                    bool (False if the class is locked or if a value is not conform)
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(connectionState, str) and self.check_response_time_conformity(responseTime):
                self.hostConnectionState = connectionState
                self.hostResponseTime = responseTime
                self.hostLastResponseDatetime = datetime.now(timezone.utc)
                success = True

        return success

    def set_no_response(self, connectionState: str):
        """
            method used for note that the computer has not answered: the datetime of its last answer is kept
            (connectionState: result of the check, "timeout", "unreachable" or "unknownHost")

                return:
                    bool (False if the class is locked or if a value is not conform)
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(connectionState, str):
                self.hostConnectionState = connectionState
                self.hostResponseTime = UNKNOWN_RESPONSE_TIME
                success = True

        return success

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the saved datetime of the host, called by __init_from_dict__ after the creation of the class

                return:
                    bool
        """
        isoFormat = data["hostLastResponseDatetimeIsoFormat"]

        if self.check_attribute_type_conformity(isoFormat, str) == False:
            raise TypeError("hostLastResponseDatetimeIsoFormat must be str")

        lastResponseDatetime = None

        if isoFormat != "":
            lastResponseDatetime = self.get_utc_datetime_from_iso_format(isoFormat)

        self._hostLastResponseDatetime = lastResponseDatetime

        return True

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "hostName":
                        self.hostName = updateData[key]
                        success = True

                    elif key == "hostAddress":
                        self.hostAddress = updateData[key]
                        success = True

                    elif key == "hostPort":
                        self.hostPort = updateData[key]
                        success = True

                    elif key == "hostState":
                        self.hostState = updateData[key]
                        success = True

                    elif key == "hostConnectionState":
                        self.hostConnectionState = updateData[key]
                        success = True

                    elif key == "hostResponseTime":
                        self.hostResponseTime = updateData[key]
                        success = True

                    elif key == "hostLastResponseDatetime":
                        self.hostLastResponseDatetime = updateData[key]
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

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'hostName': self.hostName,
                    'hostAddress': self.hostAddress,
                    'hostPort': self.hostPort,
                    'hostState': self.hostState,
                    'hostConnectionState': self.hostConnectionState,
                    'hostResponseTime': self.hostResponseTime,
                    'hostLastResponseDatetimeIsoFormat': self.hostLastResponseDatetimeIsoFormat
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
                    self.hostName = data['hostName']
                    self.hostAddress = data['hostAddress']
                    self.hostPort = data['hostPort']
                    self.hostState = data['hostState']
                    self.hostConnectionState = data['hostConnectionState']
                    self.hostResponseTime = data['hostResponseTime']
                    self.restore_informations(data)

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
            (the address is not written)

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                hostName: {self.hostName}\n\
                hostPort: {self.hostPort}\n\
                hostState: {self.hostState}\n\
                hostConnectionState: {self.hostConnectionState}\n\
                hostResponseTime: {self.hostResponseTime}\n\
                hostLastResponseDatetimeIsoFormat: {self.hostLastResponseDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT