"""extra import"""
from datetime import datetime, timezone

"""core imports"""
from classes.mainClass import *
from classes.tools.networkTools.networkTool import NetworkTool

"""basic values"""
BASIC_DESCRIPTION = "instance of server client"
BASIC_CLASS_DESCRIPTION = "class which keeps the informations of a client known by a network server"

class ServerClient(MainClass):
    """
        class which keeps the informations of a client known by a network server:
        the NetworkServer creates one for each program which connects to it, and keeps it when the program is disconnected

            difference with NetworkClient:
                NetworkClient: used by the program which connects, it opens the connection and sends the messages
                ServerClient: used by the server, it only describes this program (it sends nothing)

            example:
                client = server.get_client("kitchen")

                if client is not None and client.serverClientIsConnected == False:
                    print(client.serverClientLastMessageDatetime)

            example of mod, a client which knows its room:
                class RoomClient(ServerClient):
                    @property
                    def room(self):
                        return self.extraData.get("room", "")

                class HomeServer(NetworkServer):
                    def create_client(self, clientName):
                        return RoomClient(serverClientName=clientName, readOnly=False)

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

                serverClientName: str
                serverClientAddress: str
                serverClientIsConnected: bool
                serverClientLastConnectionDatetime: datetime
                serverClientLastMessageDatetime: datetime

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

                server client informations:
                    serverClientName: name of the client on the network, "" if it is unknown (str)
                    serverClientAddress: last ip address of the client, "" if it is unknown, it is never written in an event (str)
                    serverClientIsConnected: allow to know if the client is connected to the server (bool)
                    serverClientLastConnectionDatetime: datetime of the last connection of the client, in UTC (datetime (None: never connected))
                    serverClientLastConnectionDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str ("": never connected)) (readonly)
                    serverClientLastMessageDatetime: datetime of the last message accepted by the server, in UTC (datetime (None: no message))
                    serverClientLastMessageDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str ("": no message)) (readonly)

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
                    check_name_conformity: method used for check if a value can be the name of a client (return: bool)
                    convert_client_datetime: method used for convert a datetime of the client in UTC (return: datetime (None if the datetime is unknown))
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__ (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ServerClient)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ServerClient)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ServerClient)

                check methods:
                    check_serverClientName_conformity: method used for check the conformity of the serverClientName attribute (return: bool)
                    check_serverClientAddress_conformity: method used for check the conformity of the serverClientAddress attribute (return: bool)
                    check_serverClientIsConnected_conformity: method used for check the conformity of the serverClientIsConnected attribute (return: bool)
                    check_serverClientLastConnectionDatetime_conformity: method used for check the conformity of the serverClientLastConnectionDatetime attribute (return: bool)
                    check_serverClientLastMessageDatetime_conformity: method used for check the conformity of the serverClientLastMessageDatetime attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                connection methods (called by the NetworkServer):
                    set_connected: method used for note that the client is connected (return: bool (False if the class is locked or if the address is not conform))
                    set_disconnected: method used for note that the client is disconnected (return: bool (False if the class is locked))
                    set_message_received: method used for note that the server has accepted a message of the client (return: bool (False if the class is locked))

                restore methods:
                    restore_informations: method used for restore the saved datetimes of the client, called by __init_from_dict__ (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (a locked class does not change anymore: it does not follow the connections of the client, NetworkServer.is_client_connected always does)
            (an address is not a proof of identity: only the signature of the messages is one)
    """

    def __init__(self, serverClientName: str = "", serverClientAddress: str = "", serverClientIsConnected: bool = False, serverClientLastConnectionDatetime: datetime = None, serverClientLastMessageDatetime: datetime = None, id: int = 0, readOnly: bool = True, classType: str = "ServerClient", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ServerClient", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if serverClientName == "" or self.check_name_conformity(serverClientName):
                if serverClientAddress == "" or NetworkTool.check_address_conformity(serverClientAddress):
                    if self.check_attribute_type_conformity(serverClientIsConnected, bool):
                        if serverClientLastConnectionDatetime is None or self.check_attribute_type_conformity(serverClientLastConnectionDatetime, datetime):
                            if serverClientLastMessageDatetime is None or self.check_attribute_type_conformity(serverClientLastMessageDatetime, datetime):
                                self._serverClientName = serverClientName
                                self._serverClientAddress = serverClientAddress
                                self._serverClientIsConnected = serverClientIsConnected
                                self._serverClientLastConnectionDatetime = self.convert_client_datetime(serverClientLastConnectionDatetime, "serverClientLastConnectionDatetime")
                                self._serverClientLastMessageDatetime = self.convert_client_datetime(serverClientLastMessageDatetime, "serverClientLastMessageDatetime")
                            else:
                                raise TypeError("serverClientLastMessageDatetime must be datetime or None")
                        else:
                            raise TypeError("serverClientLastConnectionDatetime must be datetime or None")
                    else:
                        raise TypeError("serverClientIsConnected must be bool")
                else:
                    raise TypeError("serverClientAddress must be an ip address")
            else:
                raise TypeError("serverClientName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a client: same rule as the NetworkServer
            (imported here and not at the beginning of the file: NetworkServer imports the class ServerClient)

                return:
                    bool
        """
        from classes.networks.networkServer import NetworkServer

        return NetworkServer.check_name_conformity(name)

    @staticmethod
    def convert_client_datetime(value: datetime, attributeName: str):
        """
            method used for convert a datetime of the client in UTC, a datetime without timezone is in the local time of the computer

                return:
                    datetime (None if the datetime is unknown)
        """
        utcDatetime = None

        if value is not None:
            utcDatetime = MainClass.get_utc_datetime(value)

            if utcDatetime is None:
                raise ValueError(f"{attributeName} is out of the dates known by python")

        return utcDatetime

    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (a datetime can be unknown: its text is then empty, restore_informations reads it)

                return:
                    list(str)
        """
        return ["serverClientLastConnectionDatetime", "serverClientLastMessageDatetime"]

    ###Properties###
    @property
    def serverClientName(self):
        return self._serverClientName

    @serverClientName.setter
    def serverClientName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._serverClientName = value
                self.update_update_informations()
            else:
                raise TypeError("serverClientName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def serverClientAddress(self):
        return self._serverClientAddress

    @serverClientAddress.setter
    def serverClientAddress(self, value):
        if self.readOnly == False:
            if value == "" or NetworkTool.check_address_conformity(value):
                self._serverClientAddress = value
                self.update_update_informations()
            else:
                raise TypeError("serverClientAddress must be an ip address")
        else:
            raise PermissionError("readOnly class")

    @property
    def serverClientIsConnected(self):
        return self._serverClientIsConnected

    @serverClientIsConnected.setter
    def serverClientIsConnected(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._serverClientIsConnected = value
                self.update_update_informations()
            else:
                raise TypeError("serverClientIsConnected must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def serverClientLastConnectionDatetime(self):
        return self._serverClientLastConnectionDatetime

    @serverClientLastConnectionDatetime.setter
    def serverClientLastConnectionDatetime(self, value):
        if self.readOnly == False:
            if value is None or self.check_attribute_type_conformity(value, datetime):
                self._serverClientLastConnectionDatetime = self.convert_client_datetime(value, "serverClientLastConnectionDatetime")
                self.update_update_informations()
            else:
                raise TypeError("serverClientLastConnectionDatetime must be datetime or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def serverClientLastConnectionDatetimeIsoFormat(self):
        isoFormat = ""

        if self.serverClientLastConnectionDatetime is not None:
            isoFormat = self.serverClientLastConnectionDatetime.isoformat()

        return isoFormat

    @serverClientLastConnectionDatetimeIsoFormat.setter
    def serverClientLastConnectionDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def serverClientLastMessageDatetime(self):
        return self._serverClientLastMessageDatetime

    @serverClientLastMessageDatetime.setter
    def serverClientLastMessageDatetime(self, value):
        if self.readOnly == False:
            if value is None or self.check_attribute_type_conformity(value, datetime):
                self._serverClientLastMessageDatetime = self.convert_client_datetime(value, "serverClientLastMessageDatetime")
                self.update_update_informations()
            else:
                raise TypeError("serverClientLastMessageDatetime must be datetime or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def serverClientLastMessageDatetimeIsoFormat(self):
        isoFormat = ""

        if self.serverClientLastMessageDatetime is not None:
            isoFormat = self.serverClientLastMessageDatetime.isoformat()

        return isoFormat

    @serverClientLastMessageDatetimeIsoFormat.setter
    def serverClientLastMessageDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_serverClientName_conformity(self):
        """
            method used for check the serverClientName attribute conformity

                return:
                    bool
        """
        serverClientNameIsConform = False

        if self.serverClientName == "" or self.check_name_conformity(self.serverClientName):
            serverClientNameIsConform = True

        return serverClientNameIsConform

    def check_serverClientAddress_conformity(self):
        """
            method used for check the serverClientAddress attribute conformity

                return:
                    bool
        """
        serverClientAddressIsConform = False

        if self.serverClientAddress == "" or NetworkTool.check_address_conformity(self.serverClientAddress):
            serverClientAddressIsConform = True

        return serverClientAddressIsConform

    def check_serverClientIsConnected_conformity(self):
        """
            method used for check the serverClientIsConnected attribute conformity

                return:
                    bool
        """
        serverClientIsConnectedIsConform = False

        if self.check_attribute_type_conformity(self.serverClientIsConnected, bool):
            serverClientIsConnectedIsConform = True

        return serverClientIsConnectedIsConform

    def check_serverClientLastConnectionDatetime_conformity(self):
        """
            method used for check the serverClientLastConnectionDatetime attribute conformity

                return:
                    bool
        """
        serverClientLastConnectionDatetimeIsConform = False

        if self.serverClientLastConnectionDatetime is None or self.check_attribute_type_conformity(self.serverClientLastConnectionDatetime, datetime):
            serverClientLastConnectionDatetimeIsConform = True

        return serverClientLastConnectionDatetimeIsConform

    def check_serverClientLastMessageDatetime_conformity(self):
        """
            method used for check the serverClientLastMessageDatetime attribute conformity

                return:
                    bool
        """
        serverClientLastMessageDatetimeIsConform = False

        if self.serverClientLastMessageDatetime is None or self.check_attribute_type_conformity(self.serverClientLastMessageDatetime, datetime):
            serverClientLastMessageDatetimeIsConform = True

        return serverClientLastMessageDatetimeIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_serverClientName_conformity() and self.check_serverClientAddress_conformity()
                    and self.check_serverClientIsConnected_conformity()
                    and self.check_serverClientLastConnectionDatetime_conformity()
                    and self.check_serverClientLastMessageDatetime_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """connection methods"""
    def set_connected(self, address: str = ""):
        """
            method used for note that the client is connected, now
            (address: ip address of the client, "" if it is unknown)

                return:
                    bool (False if the class is locked or if the address is not conform)
        """
        success = False

        if self.readOnly == False:
            if address == "" or NetworkTool.check_address_conformity(address):
                self.serverClientAddress = address
                self.serverClientIsConnected = True
                self.serverClientLastConnectionDatetime = datetime.now(timezone.utc)
                success = True

        return success

    def set_disconnected(self):
        """
            method used for note that the client is disconnected: its last address and its datetimes are kept

                return:
                    bool (False if the class is locked)
        """
        success = False

        if self.readOnly == False:
            self.serverClientIsConnected = False
            success = True

        return success

    def set_message_received(self):
        """
            method used for note that the server has accepted a message of the client, now

                return:
                    bool (False if the class is locked)
        """
        success = False

        if self.readOnly == False:
            self.serverClientLastMessageDatetime = datetime.now(timezone.utc)
            success = True

        return success

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the saved datetimes of the client, called by __init_from_dict__ after the creation of the class

                return:
                    bool
        """
        clientDatetimes = {}

        for key in ["serverClientLastConnectionDatetimeIsoFormat", "serverClientLastMessageDatetimeIsoFormat"]:
            if self.check_attribute_type_conformity(data[key], str) == False:
                raise TypeError(f"{key} must be str")

            clientDatetimes[key] = None

            if data[key] != "":
                clientDatetimes[key] = self.get_utc_datetime_from_iso_format(data[key])

        self._serverClientLastConnectionDatetime = clientDatetimes["serverClientLastConnectionDatetimeIsoFormat"]
        self._serverClientLastMessageDatetime = clientDatetimes["serverClientLastMessageDatetimeIsoFormat"]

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
                    if key == "serverClientName":
                        self.serverClientName = updateData[key]
                        success = True

                    elif key == "serverClientAddress":
                        self.serverClientAddress = updateData[key]
                        success = True

                    elif key == "serverClientIsConnected":
                        self.serverClientIsConnected = updateData[key]
                        success = True

                    elif key == "serverClientLastConnectionDatetime":
                        self.serverClientLastConnectionDatetime = updateData[key]
                        success = True

                    elif key == "serverClientLastMessageDatetime":
                        self.serverClientLastMessageDatetime = updateData[key]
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
                    'serverClientName': self.serverClientName,
                    'serverClientAddress': self.serverClientAddress,
                    'serverClientIsConnected': self.serverClientIsConnected,
                    'serverClientLastConnectionDatetimeIsoFormat': self.serverClientLastConnectionDatetimeIsoFormat,
                    'serverClientLastMessageDatetimeIsoFormat': self.serverClientLastMessageDatetimeIsoFormat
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
                    self.serverClientName = data['serverClientName']
                    self.serverClientAddress = data['serverClientAddress']
                    self.serverClientIsConnected = data['serverClientIsConnected']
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
                serverClientName: {self.serverClientName}\n\
                serverClientIsConnected: {self.serverClientIsConnected}\n\
                serverClientLastConnectionDatetimeIsoFormat: {self.serverClientLastConnectionDatetimeIsoFormat}\n\
                serverClientLastMessageDatetimeIsoFormat: {self.serverClientLastMessageDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT
