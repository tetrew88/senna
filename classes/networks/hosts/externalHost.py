"""extra import"""
import re
from datetime import datetime

"""core imports"""
from classes.networks.hosts.host import *

"""basic values"""
BASIC_DESCRIPTION = "instance of external host"
BASIC_CLASS_DESCRIPTION = "class which keeps the informations of a computer which does not use senna, found on the network"

class ExternalHost(Host):
    """
        class which keeps the informations of a computer which does not use senna, found on the network:
        internet box, television, phone, printer... It is created by NetworkDiscoveryTool

            (hostName is the name given by the network, "" if the network does not know it)
            (hostPort is unknown: the discovery never tries the ports of the computers)

            example:
                for host in NetworkDiscoveryTool.find_external_hosts():
                    print(host.hostName, host.hostAddress)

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

                externalHostMacAddress: str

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

                external host informations:
                    externalHostMacAddress: number of the network card, it stays the same when the ip address changes, "" if it is unknown, it is never written in an event (str)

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
                    check_mac_address_conformity: method used for check if a value is a mac address: 6 numbers of 2 characters, in lowercase (return: bool)
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ExternalHost)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ExternalHost)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ExternalHost)

                check methods:
                    check_externalHostMacAddress_conformity: method used for check the conformity of the externalHostMacAddress attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

            (some phones change their mac address by themselves on each network: they are then seen as a new computer)
    """

    def __init__(self, externalHostMacAddress: str = "", hostName: str = "", hostAddress: str = "", hostPort: int = UNKNOWN_NETWORK_PORT, hostState: str = HOST_UNKNOWN, hostConnectionState: str = "", hostResponseTime: float = UNKNOWN_RESPONSE_TIME, hostLastResponseDatetime: datetime = None, id: int = 0, readOnly: bool = True, classType: str = "ExternalHost", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ExternalHost", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if (externalHostMacAddress == "" or self.check_mac_address_conformity(externalHostMacAddress)) == False:
                raise TypeError("externalHostMacAddress must be a mac address, example: a4:2b:b0:01:02:03")

            self._externalHostMacAddress = externalHostMacAddress

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_mac_address_conformity(macAddress):
        """
            method used for check if a value is a mac address: 6 numbers of 2 characters, in lowercase ("a4:2b:b0:01:02:03")

                return:
                    bool
        """
        macAddressIsConform = False

        if MainClass.check_attribute_type_conformity(macAddress, str):
            if re.fullmatch("[0-9a-f]{2}(:[0-9a-f]{2}){5}", macAddress) is not None:
                macAddressIsConform = True

        return macAddressIsConform

    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event

                return:
                    list(str)
        """
        return Host.get_hidden_attributes_names() + ["externalHostMacAddress"]

    ###Properties###
    @property
    def externalHostMacAddress(self):
        return self._externalHostMacAddress

    @externalHostMacAddress.setter
    def externalHostMacAddress(self, value):
        if self.readOnly == False:
            if value == "" or self.check_mac_address_conformity(value):
                self._externalHostMacAddress = value
                self.update_update_informations()
            else:
                raise TypeError("externalHostMacAddress must be a mac address, example: a4:2b:b0:01:02:03")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_externalHostMacAddress_conformity(self):
        """
            method used for check the externalHostMacAddress attribute conformity

                return:
                    bool
        """
        externalHostMacAddressIsConform = False

        if self.externalHostMacAddress == "" or self.check_mac_address_conformity(self.externalHostMacAddress):
            externalHostMacAddressIsConform = True

        return externalHostMacAddressIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Host.check_attributes_conformity(self):
            if self.check_externalHostMacAddress_conformity():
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
                    if key == "externalHostMacAddress":
                        self.externalHostMacAddress = updateData[key]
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
                    'externalHostMacAddress': self.externalHostMacAddress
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
                    self.externalHostMacAddress = data['externalHostMacAddress']

                    if Host.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success
