"""extra import"""
from datetime import datetime

"""core imports"""
from classes.networks.hosts.host import *

"""basic values"""
BASIC_DESCRIPTION = "instance of senna host"
BASIC_CLASS_DESCRIPTION = "class which keeps the informations of a program which uses senna, found on the network"

class SennaHost(Host):
    """
        class which keeps the informations of a program which uses senna, found on the network:
        it is created by NetworkDiscoveryTool when it receives the announcement of a NetworkServer or of a NetworkClient

            (hostName is the name of the program, sennaHostComputerName is the name of its computer: a computer can execute several programs)
            (the announcement is encrypted: a computer is a SennaHost only if it knows the secret key)

            example:
                host = NetworkDiscoveryTool.find_senna_host("homeAutomationSystem", secretKey)

                if host is not None:
                    print(host.hostAddress, host.hostPort)

            heritage:
                MainClass
                Host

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

                sennaHostRole: str
                sennaHostComputerName: str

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
                    hostState: state of the computer, reachable when it is found (str (HOST_UNKNOWN, HOST_REACHABLE, HOST_SLOW, HOST_UNREACHABLE))
                    hostConnectionState: always "": the computer is found, nobody connects to it (str)
                    hostResponseTime: always UNKNOWN_RESPONSE_TIME, the discovery does not measure it (float)
                    hostLastResponseDatetime: datetime of the last sign of the computer, in UTC (datetime (None: it never answered))
                    hostLastResponseDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str ("": it never answered)) (readonly)

                senna host informations:
                    sennaHostRole: role of the program (str ("": unknown, SENNA_HOST_SERVER, SENNA_HOST_CLIENT, or the role chosen by a mod))
                    sennaHostComputerName: name of the computer which executes the program, "" if it is unknown (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: SennaHost)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: SennaHost)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: SennaHost)

                check methods:
                    check_sennaHostRole_conformity: method used for check the conformity of the sennaHostRole attribute (return: bool)
                    check_sennaHostComputerName_conformity: method used for check the conformity of the sennaHostComputerName attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, sennaHostRole: str = "", sennaHostComputerName: str = "", hostName: str = "", hostAddress: str = "", hostPort: int = UNKNOWN_NETWORK_PORT, hostState: str = HOST_UNKNOWN, hostConnectionState: str = "", hostResponseTime: float = UNKNOWN_RESPONSE_TIME, hostLastResponseDatetime: datetime = None, id: int = 0, readOnly: bool = True, classType: str = "SennaHost", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "SennaHost", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Host.__init__(self,
                          hostName=hostName,
                          hostAddress=hostAddress,
                          hostPort=hostPort,
                          hostState=hostState,
                          hostConnectionState=hostConnectionState,
                          hostResponseTime=hostResponseTime,
                          hostLastResponseDatetime=hostLastResponseDatetime,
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

            if (sennaHostRole == "" or self.check_name_conformity(sennaHostRole)) == False:
                raise TypeError("sennaHostRole must be a short text without invisible character")

            if (sennaHostComputerName == "" or self.check_name_conformity(sennaHostComputerName)) == False:
                raise TypeError("sennaHostComputerName must be a short text without invisible character")

            self._sennaHostRole = sennaHostRole
            self._sennaHostComputerName = sennaHostComputerName

        except Exception as error:
            raise error

    ###Properties###
    @property
    def sennaHostRole(self):
        return self._sennaHostRole

    @sennaHostRole.setter
    def sennaHostRole(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._sennaHostRole = value
                self.update_update_informations()
            else:
                raise TypeError("sennaHostRole must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def sennaHostComputerName(self):
        return self._sennaHostComputerName

    @sennaHostComputerName.setter
    def sennaHostComputerName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._sennaHostComputerName = value
                self.update_update_informations()
            else:
                raise TypeError("sennaHostComputerName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_sennaHostRole_conformity(self):
        """
            method used for check the sennaHostRole attribute conformity

                return:
                    bool
        """
        sennaHostRoleIsConform = False

        if self.sennaHostRole == "" or self.check_name_conformity(self.sennaHostRole):
            sennaHostRoleIsConform = True

        return sennaHostRoleIsConform

    def check_sennaHostComputerName_conformity(self):
        """
            method used for check the sennaHostComputerName attribute conformity

                return:
                    bool
        """
        sennaHostComputerNameIsConform = False

        if self.sennaHostComputerName == "" or self.check_name_conformity(self.sennaHostComputerName):
            sennaHostComputerNameIsConform = True

        return sennaHostComputerNameIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Host.check_attributes_conformity(self):
            if self.check_sennaHostRole_conformity() and self.check_sennaHostComputerName_conformity():
                attributesAreConform = True

        return attributesAreConform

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
                    if key == "sennaHostRole":
                        self.sennaHostRole = updateData[key]
                        success = True

                    elif key == "sennaHostComputerName":
                        self.sennaHostComputerName = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if Host.update(self, updateData):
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
            superData = Host.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'sennaHostRole': self.sennaHostRole,
                    'sennaHostComputerName': self.sennaHostComputerName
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
                    self.sennaHostRole = data['sennaHostRole']
                    self.sennaHostComputerName = data['sennaHostComputerName']

                    if Host.from_dict(self, data):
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
            return (f"{Host.__str__(self)}\
                sennaHostRole: {self.sennaHostRole}\n\
                sennaHostComputerName: {self.sennaHostComputerName}\n")
        else:
            return NOT_CONFORM_TEXT
