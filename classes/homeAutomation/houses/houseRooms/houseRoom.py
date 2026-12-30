"""core imports"""
from globalValues import MAX_HOUSE_NAME_LENGTH
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of house room"
BASIC_CLASS_DESCRIPTION = "class which describes a room of the house"

class HouseRoom(MainClass):
    """
        class which describes a room of the house (kitchen, bedroom, garden...)

            the room does not know its devices: each device keeps the uuid of its room
                (the link is written in only one place: the room and the device can not contradict each other)
                the room can change its name without losing its devices, its uuid does not change

            example:
                kitchen = HouseRoom(houseRoomName="cuisine", houseRoomType=HOUSE_ROOM_TYPE_KITCHEN, readOnly=False)
                house.add_room(kitchen)

            example of mod, a room which knows its surface:
                class MeasuredRoom(HouseRoom):
                    @property
                    def surface(self):
                        return self.extraData.get("surface", 0)

                bedroom = MeasuredRoom(houseRoomName="chambre", extraData={"surface": 12})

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

                houseRoomName: str
                houseRoomType: str
                houseRoomFloor: int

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

                house room informations:
                    houseRoomName: name of the room, chosen by the user, "" if it is unknown (str)
                    houseRoomType: type of the room, one of HOUSE_ROOM_TYPES or an other text, "" if it is unknown (str)
                    houseRoomFloor: floor of the room (int (0: ground floor, -1: basement, 1: first floor...))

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
                    check_name_conformity: method used for check if a value can be the name or the type of a room (return: bool)
                    check_floor_conformity: method used for check if a value can be the floor of a room (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HouseRoom)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HouseRoom)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HouseRoom)

                check methods:
                    check_houseRoomName_conformity: method used for check the conformity of the houseRoomName attribute (return: bool)
                    check_houseRoomType_conformity: method used for check the conformity of the houseRoomType attribute (return: bool)
                    check_houseRoomFloor_conformity: method used for check the conformity of the houseRoomFloor attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                have methods:
                    have_type: method used for check if the room has a specific type (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (two rooms can have the same name, for example two bedrooms: only the uuid identifies a room)
            (a clone has a new uuid: it is another room, without the devices of the first one)
    """

    def __init__(self, houseRoomName: str = "", houseRoomType: str = "", houseRoomFloor: int = 0, id: int = 0, readOnly: bool = True, classType: str = "HouseRoom", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HouseRoom", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if houseRoomName == "" or self.check_name_conformity(houseRoomName):
                if houseRoomType == "" or self.check_name_conformity(houseRoomType):
                    if self.check_floor_conformity(houseRoomFloor):
                        self._houseRoomName = houseRoomName
                        self._houseRoomType = houseRoomType
                        self._houseRoomFloor = houseRoomFloor
                    else:
                        raise TypeError("houseRoomFloor must be int")
                else:
                    raise TypeError("houseRoomType must be a short text without invisible character")
            else:
                raise TypeError("houseRoomName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name or the type of a room: a text of 1 to 100 visible characters
            (the names are written in the logs: a line break would allow to write a false line)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if 0 < len(name) <= MAX_HOUSE_NAME_LENGTH and name.isprintable() and name.strip() == name:
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_floor_conformity(floor):
        """
            method used for check if a value can be the floor of a room
            (python accepts True and False as int: they are refused here)

                return:
                    bool
        """
        floorIsConform = False

        if MainClass.check_attribute_type_conformity(floor, int) and MainClass.check_attribute_type_conformity(floor, bool) == False:
            floorIsConform = True

        return floorIsConform

    ###Properties###
    @property
    def houseRoomName(self):
        return self._houseRoomName

    @houseRoomName.setter
    def houseRoomName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._houseRoomName = value
                self.update_update_informations()
            else:
                raise TypeError("houseRoomName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def houseRoomType(self):
        return self._houseRoomType

    @houseRoomType.setter
    def houseRoomType(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._houseRoomType = value
                self.update_update_informations()
            else:
                raise TypeError("houseRoomType must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def houseRoomFloor(self):
        return self._houseRoomFloor

    @houseRoomFloor.setter
    def houseRoomFloor(self, value):
        if self.readOnly == False:
            if self.check_floor_conformity(value):
                self._houseRoomFloor = value
                self.update_update_informations()
            else:
                raise TypeError("houseRoomFloor must be int")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_houseRoomName_conformity(self):
        """
            method used for check the houseRoomName attribute conformity

                return:
                    bool
        """
        houseRoomNameIsConform = False

        if self.houseRoomName == "" or self.check_name_conformity(self.houseRoomName):
            houseRoomNameIsConform = True

        return houseRoomNameIsConform

    def check_houseRoomType_conformity(self):
        """
            method used for check the houseRoomType attribute conformity

                return:
                    bool
        """
        houseRoomTypeIsConform = False

        if self.houseRoomType == "" or self.check_name_conformity(self.houseRoomType):
            houseRoomTypeIsConform = True

        return houseRoomTypeIsConform

    def check_houseRoomFloor_conformity(self):
        """
            method used for check the houseRoomFloor attribute conformity

                return:
                    bool
        """
        houseRoomFloorIsConform = False

        if self.check_floor_conformity(self.houseRoomFloor):
            houseRoomFloorIsConform = True

        return houseRoomFloorIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_houseRoomName_conformity()
                    and self.check_houseRoomType_conformity()
                    and self.check_houseRoomFloor_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """have methods"""
    def have_type(self, roomType: str):
        """
            method used for check if the room has a specific type

                example:
                    room.have_type(HOUSE_ROOM_TYPE_KITCHEN)

                return:
                    bool
        """
        haveType = False

        if self.houseRoomType == roomType:
            haveType = True

        return haveType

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
                    if key == "houseRoomName":
                        self.houseRoomName = updateData[key]
                        success = True

                    elif key == "houseRoomType":
                        self.houseRoomType = updateData[key]
                        success = True

                    elif key == "houseRoomFloor":
                        self.houseRoomFloor = updateData[key]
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
                    'houseRoomName': self.houseRoomName,
                    'houseRoomType': self.houseRoomType,
                    'houseRoomFloor': self.houseRoomFloor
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
                    self.houseRoomName = data['houseRoomName']
                    self.houseRoomType = data['houseRoomType']
                    self.houseRoomFloor = data['houseRoomFloor']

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

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                houseRoomName: {self.houseRoomName}\n\
                houseRoomType: {self.houseRoomType}\n\
                houseRoomFloor: {self.houseRoomFloor}\n")
        else:
            return NOT_CONFORM_TEXT
