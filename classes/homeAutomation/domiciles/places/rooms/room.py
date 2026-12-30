"""core imports"""
from classes.homeAutomation.domiciles.places.place import *

"""basic values"""
BASIC_DESCRIPTION = "instance of room"
BASIC_CLASS_DESCRIPTION = "class which describes a room of the domicile"

class Room(Place):
    """
        class which describes a room of the domicile (kitchen, bedroom, garage...): it is a place with a floor

            example:
                kitchen = Room(placeName="cuisine", placeType=ROOM_TYPE_KITCHEN, roomFloor=0, placeLength=4, placeWidth=3.5, readOnly=False)
                domicile.add_place(kitchen)
                print(kitchen.placeSurface) -> 14.0

            example of mod, a room which knows the color of its walls:
                class PaintedRoom(Room):
                    @property
                    def color(self):
                        return self.extraData.get("color", "")

                bedroom = PaintedRoom(placeName="chambre", extraData={"color": "blue"})

            heritage:
                Place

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

                placeName: str
                placeType: str
                placeLength: float (in meters, None: unknown)
                placeWidth: float (in meters, None: unknown)
                placeHeight: float (in meters, None: unknown)
                placePlanFile: str
                placeModelFile: str
                roomFloor: int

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

                place informations:
                    placeId: identifier of the place, it is its uuid: the devices keep it (str) (readonly)
                    placeName: name of the place, chosen by the user, "" if it is unknown (str)
                    placeType: type of the place, one of ROOM_TYPES, of EXTERIOR_TYPES, or an other text, "" if it is unknown (str)
                    placeLength: length of the place in meters (float (None: unknown))
                    placeWidth: width of the place in meters (float (None: unknown))
                    placeHeight: height of the place in meters (float (None: unknown))
                    placeSurface: length x width, in square meters (float (None: a dimension is unknown)) (readonly)
                    placeVolume: length x width x height, in cubic meters (float (None: a dimension is unknown)) (readonly)
                    placePlanFile: file of the plan of the place, for show it later in 2D, "" if there is none (str)
                    placeModelFile: file of the model of the place, for show it later in 3D, "" if there is none (str)

                room informations:
                    roomId: identifier of the room, same value as placeId (str) (readonly)
                    roomFloor: floor of the room (int (0: ground floor, -1: basement, 1: first floor...))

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
                    check_name_conformity: method used for check if a value can be the name or the type of a place (return: bool)
                    check_dimension_conformity: method used for check if a value can be a dimension in meters (return: bool)
                    convert_dimension: method used for convert a conform dimension in float (return: float (None if the dimension is unknown))
                    check_file_conformity: method used for check if a value can be the reference of a file: a relative path (return: bool)
                    check_floor_conformity: method used for check if a value can be the floor of a room (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Room)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Room)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Room)

                check methods:
                    check_placeName_conformity: method used for check the conformity of the placeName attribute (return: bool)
                    check_placeType_conformity: method used for check the conformity of the placeType attribute (return: bool)
                    check_placeLength_conformity: method used for check the conformity of the placeLength attribute (return: bool)
                    check_placeWidth_conformity: method used for check the conformity of the placeWidth attribute (return: bool)
                    check_placeHeight_conformity: method used for check the conformity of the placeHeight attribute (return: bool)
                    check_placePlanFile_conformity: method used for check the conformity of the placePlanFile attribute (return: bool)
                    check_placeModelFile_conformity: method used for check the conformity of the placeModelFile attribute (return: bool)
                    check_roomFloor_conformity: method used for check the conformity of the roomFloor attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                have methods:
                    have_type: method used for check if the place has a specific type (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

    """

    def __init__(self, placeName: str = "", placeType: str = "", placeLength: float = None, placeWidth: float = None, placeHeight: float = None, placePlanFile: str = "", placeModelFile: str = "", roomFloor: int = 0, id: int = 0, readOnly: bool = True, classType: str = "Room", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Room", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Place.__init__(self,
                           placeName=placeName,
                           placeType=placeType,
                           placeLength=placeLength,
                           placeWidth=placeWidth,
                           placeHeight=placeHeight,
                           placePlanFile=placePlanFile,
                           placeModelFile=placeModelFile,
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

            if self.check_floor_conformity(roomFloor):
                self._roomFloor = roomFloor
            else:
                raise TypeError("roomFloor must be int")

        except Exception as error:
            raise error

    ###static methods###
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
    def roomId(self):
        return self.placeId

    @roomId.setter
    def roomId(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def roomFloor(self):
        return self._roomFloor

    @roomFloor.setter
    def roomFloor(self, value):
        if self.readOnly == False:
            if self.check_floor_conformity(value):
                self._roomFloor = value
                self.update_update_informations()
            else:
                raise TypeError("roomFloor must be int")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_roomFloor_conformity(self):
        """
            method used for check the roomFloor attribute conformity

                return:
                    bool
        """
        roomFloorIsConform = False

        if self.check_floor_conformity(self.roomFloor):
            roomFloorIsConform = True

        return roomFloorIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if Place.check_attributes_conformity(self):
            if self.check_roomFloor_conformity():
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
                    if key == "roomFloor":
                        self.roomFloor = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if Place.update(self, updateData):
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
            superData = Place.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'roomId': self.roomId,
                    'roomFloor': self.roomFloor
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
                    self.roomFloor = data['roomFloor']

                    if Place.from_dict(self, data):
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
            return (f"{Place.__str__(self)}\
                roomId: {self.roomId}\n\
                roomFloor: {self.roomFloor}\n")
        else:
            return NOT_CONFORM_TEXT
