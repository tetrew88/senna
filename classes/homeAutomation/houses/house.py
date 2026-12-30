"""extra import"""
import copy

"""core imports"""
from classes.mainClass import *
from classes.homeAutomation.houses.houseRooms.houseRoom import HouseRoom

"""basic values"""
BASIC_DESCRIPTION = "instance of house"
BASIC_CLASS_DESCRIPTION = "class which describes a house and contains its rooms"

class House(MainClass):
    """
        class which describes a house and contains its rooms

            the uuid of the house identifies it: it is saved with the house and does not change when its name changes
            the house does not know its devices: each device keeps the uuid of its house and of its room

            example:
                house = House(houseName="maison", readOnly=False)
                kitchen = HouseRoom(houseRoomName="cuisine", houseRoomType=HOUSE_ROOM_TYPE_KITCHEN, readOnly=False)
                house.add_room(kitchen)

                room = house.get_room(kitchen.uuid)

                if room is not None:
                    print(room.houseRoomName)

            example of mod, a room with its own class: the house finds this class alone when it is loaded, the mod has nothing to register
                class MeasuredRoom(HouseRoom):
                    @property
                    def surface(self):
                        return self.extraData.get("surface", 0)

                house.add_room(MeasuredRoom(houseRoomName="chambre", extraData={"surface": 12}))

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

                houseName: str
                houseRooms: list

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

                house informations:
                    houseName: name of the house, chosen by the user, "" if it is unknown (str)
                    houseRooms: rooms of the house, in the order of their addition, the list is a copy: use add_room and remove_room for change it (list(HouseRoom))
                    houseRoomsCount: number of rooms (int) (readonly)
                    houseFloors: floors which have a room, from the lowest to the highest (list(int)) (readonly)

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
                    check_name_conformity: method used for check if a value can be the name of a house (return: bool)
                    check_rooms_conformity: method used for check if a value is a list of conform rooms, all different (return: bool)
                    get_room_class: method used for get a class of room from its name (return: class (None if the name is unknown))
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__ (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: House)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: House)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: House)

                check methods:
                    check_houseName_conformity: method used for check the conformity of the houseName attribute (return: bool)
                    check_houseRooms_conformity: method used for check the conformity of the houseRooms attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                have methods:
                    have_room: method used for check if the house has a room (return: bool)

                get methods:
                    get_room: method used for get a room from its uuid (return: HouseRoom (None if the house does not have it))
                    get_rooms_by_name: method used for get the rooms which have a name, capital letters or not (return: list(HouseRoom))
                    get_rooms_by_type: method used for get the rooms of a type (return: list(HouseRoom))
                    get_rooms_by_floor: method used for get the rooms of a floor (return: list(HouseRoom))

                add methods:
                    add_room: method used for add a room (return: bool (False if the class is locked, if the room is not conform or already in the house))

                remove methods:
                    remove_room: method used for remove a room from its uuid (return: bool (False if the class is locked or if the house does not have the room))

                restore methods:
                    restore_informations: method used for restore the saved rooms, called by __init_from_dict__ (return: bool)
                    restore_rooms: method used for build again the rooms from their data (return: bool)
                    restore_room: method used for build again one room, with its own class if it is known (return: HouseRoom)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (a locked house gives copies of its rooms: a change of a copy has no effect on the house)
            (a room of a mod which is disabled is loaded as a simple HouseRoom: its extraData and the name of its class are kept for the return of the mod,
             but an attribute that the mod adds in its own to_dict is lost at the next save: a mod must prefer extraData)
            (a clone of the house has a new uuid, but its rooms keep their own)
    """

    def __init__(self, houseName: str = "", houseRooms: list = None, id: int = 0, readOnly: bool = True, classType: str = "House", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "House", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if houseRooms is None:
                houseRooms = []

            if houseName == "" or self.check_name_conformity(houseName):
                if self.check_rooms_conformity(houseRooms):
                    self._houseName = houseName

                    # copy: the list given can be changed later without effect on the house
                    self._houseRooms = houseRooms.copy()

                    # names of the classes not found when the house was loaded: {uuid of the room: name of its class}
                    self._unknownRoomsClasses = {}
                else:
                    raise TypeError("houseRooms must be list of conform and different HouseRoom")
            else:
                raise TypeError("houseName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a house: same rule as the name of a room

                return:
                    bool
        """
        return HouseRoom.check_name_conformity(name)

    @staticmethod
    def check_rooms_conformity(rooms):
        """
            method used for check if a value is a list of conform rooms, all different

                return:
                    bool
        """
        roomsAreConform = False
        roomsUuids = []

        if MainClass.check_attribute_type_conformity(rooms, list):
            roomsAreConform = True

            # only one bad room is enough for refuse the list
            for room in rooms:
                if MainClass.check_attribute_type_conformity(room, HouseRoom) and room.check_conformity() and room.uuid not in roomsUuids:
                    roomsUuids.append(room.uuid)
                else:
                    roomsAreConform = False
                    break

        return roomsAreConform

    @staticmethod
    def get_room_class(roomClassName: str):
        """
            method used for get a class of room from its name: HouseRoom, or one of its daughters
            (a daughter written by a mod is found as soon as the mod is loaded)

                return:
                    class (None if the name is unknown)
        """
        roomClass = None
        classesToSearch = [HouseRoom]

        while classesToSearch != [] and roomClass is None:
            currentClass = classesToSearch.pop(0)

            if currentClass.__name__ == roomClassName:
                roomClass = currentClass
            else:
                # __subclasses__: gives the direct daughters of a class, their own daughters are searched after
                classesToSearch = classesToSearch + currentClass.__subclasses__()

        return roomClass

    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (restore_informations builds again the rooms from their data)

                return:
                    list(str)
        """
        return ["houseRooms"]

    ###Properties###
    @property
    def houseName(self):
        return self._houseName

    @houseName.setter
    def houseName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._houseName = value
                self.update_update_informations()
            else:
                raise TypeError("houseName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def houseRooms(self):
        # locked house: copies of the rooms are given, their modification has no effect on the house
        if self.readOnly:
            return copy.deepcopy(self._houseRooms)

        # copy of the list only: the rooms are the ones of the house, they can be modified
        return self._houseRooms.copy()

    @houseRooms.setter
    def houseRooms(self, value):
        if self.readOnly == False:
            if self.check_rooms_conformity(value):
                self._houseRooms = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("houseRooms must be list of conform and different HouseRoom")
        else:
            raise PermissionError("readOnly class")

    @property
    def houseRoomsCount(self):
        return len(self._houseRooms)

    @houseRoomsCount.setter
    def houseRoomsCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def houseFloors(self):
        floors = []

        for room in self._houseRooms:
            if room.houseRoomFloor not in floors:
                floors.append(room.houseRoomFloor)

        return sorted(floors)

    @houseFloors.setter
    def houseFloors(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_houseName_conformity(self):
        """
            method used for check the houseName attribute conformity

                return:
                    bool
        """
        houseNameIsConform = False

        if self.houseName == "" or self.check_name_conformity(self.houseName):
            houseNameIsConform = True

        return houseNameIsConform

    def check_houseRooms_conformity(self):
        """
            method used for check the houseRooms attribute conformity

                return:
                    bool
        """
        houseRoomsIsConform = False

        if self.check_rooms_conformity(self._houseRooms):
            houseRoomsIsConform = True

        return houseRoomsIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_houseName_conformity()
                    and self.check_houseRooms_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """have methods"""
    def have_room(self, roomUuid: str):
        """
            method used for check if the house has a room

                return:
                    bool
        """
        haveRoom = False

        if self.get_room(roomUuid) is not None:
            haveRoom = True

        return haveRoom

    """get methods"""
    def get_room(self, roomUuid: str):
        """
            method used for get a room from its uuid
            (the room is the one of the house and can be modified, except if the house is locked: it is then a copy)

                example, room of a device:
                    house.get_room(device.homeAutomationDeviceRoomId)

                return:
                    HouseRoom (None if the house does not have it)
        """
        foundRoom = None

        for room in self.houseRooms:
            if room.uuid == roomUuid:
                foundRoom = room
                break

        return foundRoom

    def get_rooms_by_name(self, roomName: str):
        """
            method used for get the rooms which have a name, capital letters or not

                return:
                    list(HouseRoom) ([] if there is none)
        """
        foundRooms = []

        if self.check_attribute_type_conformity(roomName, str):
            for room in self.houseRooms:
                if room.houseRoomName.lower() == roomName.lower():
                    foundRooms.append(room)

        return foundRooms

    def get_rooms_by_type(self, roomType: str):
        """
            method used for get the rooms of a type

                return:
                    list(HouseRoom) ([] if there is none)
        """
        foundRooms = []

        for room in self.houseRooms:
            if room.have_type(roomType):
                foundRooms.append(room)

        return foundRooms

    def get_rooms_by_floor(self, roomFloor: int):
        """
            method used for get the rooms of a floor (0: ground floor)

                return:
                    list(HouseRoom) ([] if there is none)
        """
        foundRooms = []

        for room in self.houseRooms:
            if room.houseRoomFloor == roomFloor:
                foundRooms.append(room)

        return foundRooms

    """add methods"""
    def add_room(self, room: HouseRoom):
        """
            method used for add a room at the end of the rooms

                return:
                    bool (False if the class is locked, if the room is not conform or already in the house)
        """
        roomAdded = False

        if self.readOnly == False:
            if self.check_rooms_conformity(self._houseRooms + [room]):
                self._houseRooms = self._houseRooms + [room]
                self.update_update_informations()
                roomAdded = True

        return roomAdded

    """remove methods"""
    def remove_room(self, roomUuid: str):
        """
            method used for remove a room from its uuid
            (the devices of the room are not changed: the program must give them another room)

                return:
                    bool (False if the class is locked or if the house does not have the room)
        """
        roomRemoved = False

        if self.readOnly == False:
            room = self.get_room(roomUuid)

            if room is not None:
                self._houseRooms = [keptRoom for keptRoom in self._houseRooms if keptRoom is not room]
                self.update_update_informations()
                roomRemoved = True

        return roomRemoved

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the saved rooms, called by __init_from_dict__ after the creation of the class

                return:
                    bool
        """
        return self.restore_rooms(data["houseRooms"])

    def restore_rooms(self, roomsData: list):
        """
            method used for build again the rooms from their data (given by to_dict), an exception is raised if a data is bad

                return:
                    bool
        """
        rooms = []
        unknownRoomsClasses = {}

        if self.check_attribute_type_conformity(roomsData, list) == False:
            raise TypeError("houseRooms must be list")

        for roomData in roomsData:
            if self.check_attribute_type_conformity(roomData["roomClassName"], str) == False:
                raise TypeError("roomClassName must be str")

            room = self.restore_room(roomData["roomClassName"], roomData["roomData"])
            rooms.append(room)

            if type(room).__name__ != roomData["roomClassName"]:
                unknownRoomsClasses[room.uuid] = roomData["roomClassName"]

        if self.check_rooms_conformity(rooms) == False:
            raise TypeError("houseRooms must be list of conform and different HouseRoom")

        self._houseRooms = rooms
        self._unknownRoomsClasses = unknownRoomsClasses

        return True

    def restore_room(self, roomClassName: str, roomData: dict):
        """
            method used for build again one room, with its own class if it is known
            (the class of a mod which is disabled, or which fails, is replaced by HouseRoom: a mod must not prevent the house from being loaded)

                return:
                    HouseRoom (an exception is raised if a data of the room is bad)
        """
        room = None
        roomClass = self.get_room_class(roomClassName)

        if roomClass is not None:
            try:
                room = roomClass.__init_from_dict__(roomData)
            except Exception as error:
                room = None

        if room is None:
            room = HouseRoom.__init_from_dict__(roomData)

        return room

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
                    if key == "houseName":
                        self.houseName = updateData[key]
                        success = True

                    elif key == "houseRooms":
                        self.houseRooms = updateData[key]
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
        houseRooms = []

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                for room in self._houseRooms:
                    roomClassName = type(room).__name__

                    # room of a mod loaded as a simple HouseRoom: the name of its real class is kept
                    if type(room) is HouseRoom and room.uuid in self._unknownRoomsClasses:
                        roomClassName = self._unknownRoomsClasses[room.uuid]

                    houseRooms.append({
                        'roomClassName': roomClassName,
                        'roomData': room.to_dict(excludeChecksum)
                    })

                data = {
                    'houseName': self.houseName,
                    'houseRooms': houseRooms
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
                    self.houseName = data['houseName']
                    self.restore_rooms(data['houseRooms'])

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
                houseName: {self.houseName}\n\
                houseRooms: {[room.houseRoomName for room in self._houseRooms]}\n")
        else:
            return NOT_CONFORM_TEXT
