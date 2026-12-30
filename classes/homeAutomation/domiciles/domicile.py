"""extra import"""
import copy

"""core imports"""
from classes.mainClass import *
from classes.homeAutomation.domiciles.places.place import Place
from classes.homeAutomation.domiciles.places.rooms.room import Room
from classes.homeAutomation.domiciles.places.exteriors.exterior import Exterior

"""basic values"""
BASIC_DESCRIPTION = "instance of domicile"
BASIC_CLASS_DESCRIPTION = "class which describes a domicile and contains its rooms and its exteriors"

class Domicile(MainClass):
    """
        class which describes a domicile and contains its rooms and its exteriors

            the domicileId identifies the domicile: it is saved with it and does not change when its name changes
            the domicile does not know its devices: each device keeps the domicileId of its domicile and the placeId of its place

            example:
                domicile = Domicile(domicileName="maison", domicileFloorsCount=1, domicileStatus=DOMICILE_STATUS_OCCUPIED, readOnly=False)
                kitchen = Room(placeName="cuisine", placeType=ROOM_TYPE_KITCHEN, readOnly=False)
                garden = Exterior(placeName="jardin", placeType=EXTERIOR_TYPE_GARDEN, readOnly=False)
                domicile.add_place(kitchen)
                domicile.add_place(garden)

                place = domicile.get_place(kitchen.placeId)

                if place is not None:
                    print(place.placeName)

            example of mod, a room with its own class: the domicile finds this class alone when it is loaded, the mod has nothing to register
                class PaintedRoom(Room):
                    @property
                    def color(self):
                        return self.extraData.get("color", "")

                domicile.add_place(PaintedRoom(placeName="chambre", extraData={"color": "blue"}))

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

                domicileName: str
                domicilePlaces: list
                domicileFloorsCount: int
                domicileStatus: str
                domicileLength: float (in meters, None: unknown)
                domicileWidth: float (in meters, None: unknown)
                domicileHeight: float (in meters, None: unknown)
                domicilePlanFile: str
                domicileModelFile: str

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

                domicile informations:
                    domicileId: identifier of the domicile, it is its uuid: the devices keep it (str) (readonly)
                    domicileName: name of the domicile, chosen by the user, "" if it is unknown (str)
                    domicilePlaces: rooms and exteriors of the domicile, in the order of their addition, the list is a copy: use add_place and remove_place for change it (list(Place))
                    domicileRooms: only the rooms (list(Room)) (readonly)
                    domicileExteriors: only the exteriors (list(Exterior)) (readonly)
                    domicilePlacesCount: number of places (int) (readonly)
                    domicileRoomsFloors: floors which have a room, from the lowest to the highest (list(int)) (readonly)
                    domicileFloorsCount: number of floors above the ground floor, it does not depend on the rooms (int (0: only a ground floor))
                    domicileStatus: status of the domicile, one of DOMICILE_STATUSES or an other text, "" if it is unknown (str)
                    domicileLength: length of the domicile in meters (float (None: unknown))
                    domicileWidth: width of the domicile in meters (float (None: unknown))
                    domicileHeight: height of the domicile in meters (float (None: unknown))
                    domicileSurface: length x width, in square meters (float (None: a dimension is unknown)) (readonly)
                    domicileVolume: length x width x height, in cubic meters (float (None: a dimension is unknown)) (readonly)
                    domicilePlanFile: file of the plan of the domicile, for show it later in 2D, "" if there is none (str)
                    domicileModelFile: file of the model of the domicile, for show it later in 3D, "" if there is none (str)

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
                    check_name_conformity: method used for check if a value can be the name or the status of a domicile (return: bool)
                    check_floorsCount_conformity: method used for check if a value can be the number of floors of a domicile (return: bool)
                    check_dimension_conformity: method used for check if a value can be a dimension in meters (return: bool)
                    convert_dimension: method used for convert a conform dimension in float (return: float (None if the dimension is unknown))
                    check_file_conformity: method used for check if a value can be the reference of a file: a relative path (return: bool)
                    check_places_conformity: method used for check if a value is a list of conform places, all different (return: bool)
                    get_place_class: method used for get a class of place from its name (return: class (None if the name is unknown))
                    get_place_classes_names: method used for get the names of the class of a place and of its mothers (return: list(str))
                    get_restored_attributes_names: method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__ (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Domicile)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Domicile)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Domicile)

                check methods:
                    check_domicileName_conformity: method used for check the conformity of the domicileName attribute (return: bool)
                    check_domicilePlaces_conformity: method used for check the conformity of the domicilePlaces attribute (return: bool)
                    check_domicileFloorsCount_conformity: method used for check the conformity of the domicileFloorsCount attribute (return: bool)
                    check_domicileStatus_conformity: method used for check the conformity of the domicileStatus attribute (return: bool)
                    check_domicileLength_conformity: method used for check the conformity of the domicileLength attribute (return: bool)
                    check_domicileWidth_conformity: method used for check the conformity of the domicileWidth attribute (return: bool)
                    check_domicileHeight_conformity: method used for check the conformity of the domicileHeight attribute (return: bool)
                    check_domicilePlanFile_conformity: method used for check the conformity of the domicilePlanFile attribute (return: bool)
                    check_domicileModelFile_conformity: method used for check the conformity of the domicileModelFile attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                have methods:
                    have_place: method used for check if the domicile has a place (return: bool)
                    have_status: method used for check if the domicile has a specific status (return: bool)

                get methods:
                    get_place: method used for get a place from its placeId (return: Place (None if the domicile does not have it))
                    get_places_by_name: method used for get the places which have a name, capital letters or not (return: list(Place))
                    get_places_by_type: method used for get the places of a type (return: list(Place))
                    get_rooms_by_floor: method used for get the rooms of a floor (return: list(Room))

                add methods:
                    add_place: method used for add a place (return: bool (False if the class is locked, if the place is not conform or already in the domicile))

                remove methods:
                    remove_place: method used for remove a place from its placeId (return: bool (False if the class is locked or if the domicile does not have the place))

                restore methods:
                    restore_informations: method used for restore the saved places, called by __init_from_dict__ (return: bool)
                    restore_places: method used for build again the places from their data (return: bool)
                    restore_place: method used for build again one place, with the first of its classes which is known (return: Place)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (a locked domicile gives copies of its places: a change of a copy has no effect on the domicile)
            (a place of a mod which is disabled is loaded with the first known mother of its class (Room, Exterior...): its extraData and its class are kept for the return of the mod,
             but an attribute that the mod adds in its own to_dict is lost at the next save: a mod must prefer extraData)
            (a clone of the domicile has a new domicileId, but its places keep their placeId)
    """

    def __init__(self, domicileName: str = "", domicilePlaces: list = None, domicileFloorsCount: int = 0, domicileStatus: str = "", domicileLength: float = None, domicileWidth: float = None, domicileHeight: float = None, domicilePlanFile: str = "", domicileModelFile: str = "", id: int = 0, readOnly: bool = True, classType: str = "Domicile", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Domicile", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if domicilePlaces is None:
                domicilePlaces = []

            if self.check_floorsCount_conformity(domicileFloorsCount) == False:
                raise TypeError("domicileFloorsCount must be int, 0 or more")

            if (domicileStatus == "" or self.check_name_conformity(domicileStatus)) == False:
                raise TypeError("domicileStatus must be a short text without invisible character")

            if (domicileLength is None or self.check_dimension_conformity(domicileLength)) == False:
                raise TypeError("domicileLength must be a number of meters bigger than 0, or None")

            if (domicileWidth is None or self.check_dimension_conformity(domicileWidth)) == False:
                raise TypeError("domicileWidth must be a number of meters bigger than 0, or None")

            if (domicileHeight is None or self.check_dimension_conformity(domicileHeight)) == False:
                raise TypeError("domicileHeight must be a number of meters bigger than 0, or None")

            if (domicilePlanFile == "" or self.check_file_conformity(domicilePlanFile)) == False:
                raise TypeError("domicilePlanFile must be the relative path of a file, or an empty text")

            if (domicileModelFile == "" or self.check_file_conformity(domicileModelFile)) == False:
                raise TypeError("domicileModelFile must be the relative path of a file, or an empty text")

            if domicileName == "" or self.check_name_conformity(domicileName):
                if self.check_places_conformity(domicilePlaces):
                    self._domicileName = domicileName
                    self._domicileFloorsCount = domicileFloorsCount
                    self._domicileStatus = domicileStatus
                    self._domicileLength = self.convert_dimension(domicileLength)
                    self._domicileWidth = self.convert_dimension(domicileWidth)
                    self._domicileHeight = self.convert_dimension(domicileHeight)
                    self._domicilePlanFile = domicilePlanFile
                    self._domicileModelFile = domicileModelFile

                    # copy: the list given can be changed later without effect on the domicile
                    self._domicilePlaces = domicilePlaces.copy()

                    # classes not found when the domicile was loaded: {placeId: names of the class and of its mothers}
                    self._unknownPlacesClasses = {}
                else:
                    raise TypeError("domicilePlaces must be list of conform and different Place")
            else:
                raise TypeError("domicileName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name or the status of a domicile: same rule as the name of a place

                return:
                    bool
        """
        return Place.check_name_conformity(name)

    @staticmethod
    def check_floorsCount_conformity(floorsCount):
        """
            method used for check if a value can be the number of floors of a domicile: 0 or more

                return:
                    bool
        """
        floorsCountIsConform = False

        if Room.check_floor_conformity(floorsCount) and floorsCount >= 0:
            floorsCountIsConform = True

        return floorsCountIsConform

    @staticmethod
    def check_dimension_conformity(dimension):
        """
            method used for check if a value can be a dimension in meters: same rule as the dimensions of a place

                return:
                    bool
        """
        return Place.check_dimension_conformity(dimension)

    @staticmethod
    def convert_dimension(dimension):
        """
            method used for convert a conform dimension in float: same rule as the dimensions of a place

                return:
                    float (None if the dimension is unknown)
        """
        return Place.convert_dimension(dimension)

    @staticmethod
    def check_file_conformity(filePath):
        """
            method used for check if a value can be the reference of a file: same rule as the files of a place

                return:
                    bool
        """
        return Place.check_file_conformity(filePath)

    @staticmethod
    def check_places_conformity(places):
        """
            method used for check if a value is a list of conform places, all different

                return:
                    bool
        """
        placesAreConform = False
        placesIds = []

        if MainClass.check_attribute_type_conformity(places, list):
            placesAreConform = True

            # only one bad place is enough for refuse the list
            for place in places:
                if MainClass.check_attribute_type_conformity(place, Place) and place.check_conformity() and place.placeId not in placesIds:
                    placesIds.append(place.placeId)
                else:
                    placesAreConform = False
                    break

        return placesAreConform

    @staticmethod
    def get_place_class(placeClassName: str):
        """
            method used for get a class of place from its name: Place, or one of its daughters (Room, Exterior...)
            (a daughter written by a mod is found as soon as the mod is loaded)

                return:
                    class (None if the name is unknown)
        """
        placeClass = None
        classesToSearch = [Place]

        while classesToSearch != [] and placeClass is None:
            currentClass = classesToSearch.pop(0)

            if currentClass.__name__ == placeClassName:
                placeClass = currentClass
            else:
                # __subclasses__: gives the direct daughters of a class, their own daughters are searched after
                classesToSearch = classesToSearch + currentClass.__subclasses__()

        return placeClass

    @staticmethod
    def get_place_classes_names(place: Place):
        """
            method used for get the name of the class of a place, then the names of its mothers until Place
            (they are saved with the place: if the class of a mod is not found, the place is loaded with the first known mother)

                example:
                    PaintedRoom -> ["PaintedRoom", "Room", "Place"]

                return:
                    list(str)
        """
        classesNames = []

        # __mro__: the class, then its mother, then the mother of its mother...
        for currentClass in type(place).__mro__:
            if issubclass(currentClass, Place):
                classesNames.append(currentClass.__name__)

        return classesNames

    @staticmethod
    def get_restored_attributes_names():
        """
            method used for get the names of the attributes which are not given to the __init__ by __init_from_dict__
            (restore_informations builds again the places from their data)

                return:
                    list(str)
        """
        return ["domicilePlaces"]

    ###Properties###
    @property
    def domicileId(self):
        return self.uuid

    @domicileId.setter
    def domicileId(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def domicileName(self):
        return self._domicileName

    @domicileName.setter
    def domicileName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._domicileName = value
                self.update_update_informations()
            else:
                raise TypeError("domicileName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicilePlaces(self):
        # locked domicile: copies of the places are given, their modification has no effect on the domicile
        if self.readOnly:
            return copy.deepcopy(self._domicilePlaces)

        # copy of the list only: the places are the ones of the domicile, they can be modified
        return self._domicilePlaces.copy()

    @domicilePlaces.setter
    def domicilePlaces(self, value):
        if self.readOnly == False:
            if self.check_places_conformity(value):
                self._domicilePlaces = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("domicilePlaces must be list of conform and different Place")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicileRooms(self):
        rooms = []

        for place in self.domicilePlaces:
            if self.check_attribute_type_conformity(place, Room):
                rooms.append(place)

        return rooms

    @domicileRooms.setter
    def domicileRooms(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def domicileExteriors(self):
        exteriors = []

        for place in self.domicilePlaces:
            if self.check_attribute_type_conformity(place, Exterior):
                exteriors.append(place)

        return exteriors

    @domicileExteriors.setter
    def domicileExteriors(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def domicilePlacesCount(self):
        return len(self._domicilePlaces)

    @domicilePlacesCount.setter
    def domicilePlacesCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def domicileRoomsFloors(self):
        floors = []

        for room in self.domicileRooms:
            if room.roomFloor not in floors:
                floors.append(room.roomFloor)

        return sorted(floors)

    @domicileRoomsFloors.setter
    def domicileRoomsFloors(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def domicileFloorsCount(self):
        return self._domicileFloorsCount

    @domicileFloorsCount.setter
    def domicileFloorsCount(self, value):
        if self.readOnly == False:
            if self.check_floorsCount_conformity(value):
                self._domicileFloorsCount = value
                self.update_update_informations()
            else:
                raise TypeError("domicileFloorsCount must be int, 0 or more")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicileStatus(self):
        return self._domicileStatus

    @domicileStatus.setter
    def domicileStatus(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._domicileStatus = value
                self.update_update_informations()
            else:
                raise TypeError("domicileStatus must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicileLength(self):
        return self._domicileLength

    @domicileLength.setter
    def domicileLength(self, value):
        if self.readOnly == False:
            if value is None or self.check_dimension_conformity(value):
                self._domicileLength = self.convert_dimension(value)
                self.update_update_informations()
            else:
                raise TypeError("domicileLength must be a number of meters bigger than 0, or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicileWidth(self):
        return self._domicileWidth

    @domicileWidth.setter
    def domicileWidth(self, value):
        if self.readOnly == False:
            if value is None or self.check_dimension_conformity(value):
                self._domicileWidth = self.convert_dimension(value)
                self.update_update_informations()
            else:
                raise TypeError("domicileWidth must be a number of meters bigger than 0, or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicileHeight(self):
        return self._domicileHeight

    @domicileHeight.setter
    def domicileHeight(self, value):
        if self.readOnly == False:
            if value is None or self.check_dimension_conformity(value):
                self._domicileHeight = self.convert_dimension(value)
                self.update_update_informations()
            else:
                raise TypeError("domicileHeight must be a number of meters bigger than 0, or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicileSurface(self):
        surface = None

        if self.domicileLength is not None and self.domicileWidth is not None:
            surface = round(self.domicileLength * self.domicileWidth, 2)

        return surface

    @domicileSurface.setter
    def domicileSurface(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def domicileVolume(self):
        volume = None

        if self.domicileSurface is not None and self.domicileHeight is not None:
            volume = round(self.domicileLength * self.domicileWidth * self.domicileHeight, 2)

        return volume

    @domicileVolume.setter
    def domicileVolume(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def domicilePlanFile(self):
        return self._domicilePlanFile

    @domicilePlanFile.setter
    def domicilePlanFile(self, value):
        if self.readOnly == False:
            if value == "" or self.check_file_conformity(value):
                self._domicilePlanFile = value
                self.update_update_informations()
            else:
                raise TypeError("domicilePlanFile must be the relative path of a file, or an empty text")
        else:
            raise PermissionError("readOnly class")

    @property
    def domicileModelFile(self):
        return self._domicileModelFile

    @domicileModelFile.setter
    def domicileModelFile(self, value):
        if self.readOnly == False:
            if value == "" or self.check_file_conformity(value):
                self._domicileModelFile = value
                self.update_update_informations()
            else:
                raise TypeError("domicileModelFile must be the relative path of a file, or an empty text")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_domicileName_conformity(self):
        """
            method used for check the domicileName attribute conformity

                return:
                    bool
        """
        domicileNameIsConform = False

        if self.domicileName == "" or self.check_name_conformity(self.domicileName):
            domicileNameIsConform = True

        return domicileNameIsConform

    def check_domicilePlaces_conformity(self):
        """
            method used for check the domicilePlaces attribute conformity

                return:
                    bool
        """
        domicilePlacesIsConform = False

        if self.check_places_conformity(self._domicilePlaces):
            domicilePlacesIsConform = True

        return domicilePlacesIsConform

    def check_domicileFloorsCount_conformity(self):
        """
            method used for check the domicileFloorsCount attribute conformity

                return:
                    bool
        """
        domicileFloorsCountIsConform = False

        if self.check_floorsCount_conformity(self.domicileFloorsCount):
            domicileFloorsCountIsConform = True

        return domicileFloorsCountIsConform

    def check_domicileStatus_conformity(self):
        """
            method used for check the domicileStatus attribute conformity

                return:
                    bool
        """
        domicileStatusIsConform = False

        if self.domicileStatus == "" or self.check_name_conformity(self.domicileStatus):
            domicileStatusIsConform = True

        return domicileStatusIsConform

    def check_domicileLength_conformity(self):
        """
            method used for check the domicileLength attribute conformity

                return:
                    bool
        """
        domicileLengthIsConform = False

        if self.domicileLength is None or self.check_dimension_conformity(self.domicileLength):
            domicileLengthIsConform = True

        return domicileLengthIsConform

    def check_domicileWidth_conformity(self):
        """
            method used for check the domicileWidth attribute conformity

                return:
                    bool
        """
        domicileWidthIsConform = False

        if self.domicileWidth is None or self.check_dimension_conformity(self.domicileWidth):
            domicileWidthIsConform = True

        return domicileWidthIsConform

    def check_domicileHeight_conformity(self):
        """
            method used for check the domicileHeight attribute conformity

                return:
                    bool
        """
        domicileHeightIsConform = False

        if self.domicileHeight is None or self.check_dimension_conformity(self.domicileHeight):
            domicileHeightIsConform = True

        return domicileHeightIsConform

    def check_domicilePlanFile_conformity(self):
        """
            method used for check the domicilePlanFile attribute conformity

                return:
                    bool
        """
        domicilePlanFileIsConform = False

        if self.domicilePlanFile == "" or self.check_file_conformity(self.domicilePlanFile):
            domicilePlanFileIsConform = True

        return domicilePlanFileIsConform

    def check_domicileModelFile_conformity(self):
        """
            method used for check the domicileModelFile attribute conformity

                return:
                    bool
        """
        domicileModelFileIsConform = False

        if self.domicileModelFile == "" or self.check_file_conformity(self.domicileModelFile):
            domicileModelFileIsConform = True

        return domicileModelFileIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_domicileName_conformity()
                    and self.check_domicilePlaces_conformity()
                    and self.check_domicileFloorsCount_conformity()
                    and self.check_domicileStatus_conformity()
                    and self.check_domicileLength_conformity()
                    and self.check_domicileWidth_conformity()
                    and self.check_domicileHeight_conformity()
                    and self.check_domicilePlanFile_conformity()
                    and self.check_domicileModelFile_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """have methods"""
    def have_place(self, placeId: str):
        """
            method used for check if the domicile has a place

                return:
                    bool
        """
        havePlace = False

        if self.get_place(placeId) is not None:
            havePlace = True

        return havePlace

    def have_status(self, status: str):
        """
            method used for check if the domicile has a specific status

                example:
                    domicile.have_status(DOMICILE_STATUS_HOLIDAY)

                return:
                    bool
        """
        haveStatus = False

        if self.domicileStatus == status:
            haveStatus = True

        return haveStatus

    """get methods"""
    def get_place(self, placeId: str):
        """
            method used for get a place from its placeId
            (the place is the one of the domicile and can be modified, except if the domicile is locked: it is then a copy)

                example, place of a device:
                    domicile.get_place(device.homeAutomationDevicePlaceId)

                return:
                    Place (None if the domicile does not have it)
        """
        foundPlace = None

        for place in self.domicilePlaces:
            if place.placeId == placeId:
                foundPlace = place
                break

        return foundPlace

    def get_places_by_name(self, placeName: str):
        """
            method used for get the places which have a name, capital letters or not

                return:
                    list(Place) ([] if there is none)
        """
        foundPlaces = []

        if self.check_attribute_type_conformity(placeName, str):
            for place in self.domicilePlaces:
                if place.placeName.lower() == placeName.lower():
                    foundPlaces.append(place)

        return foundPlaces

    def get_places_by_type(self, placeType: str):
        """
            method used for get the places of a type

                return:
                    list(Place) ([] if there is none)
        """
        foundPlaces = []

        for place in self.domicilePlaces:
            if place.have_type(placeType):
                foundPlaces.append(place)

        return foundPlaces

    def get_rooms_by_floor(self, roomFloor: int):
        """
            method used for get the rooms of a floor (0: ground floor)

                return:
                    list(Room) ([] if there is none)
        """
        foundRooms = []

        for room in self.domicileRooms:
            if room.roomFloor == roomFloor:
                foundRooms.append(room)

        return foundRooms

    """add methods"""
    def add_place(self, place: Place):
        """
            method used for add a place at the end of the places

                return:
                    bool (False if the class is locked, if the place is not conform or already in the domicile)
        """
        placeAdded = False

        if self.readOnly == False:
            if self.check_places_conformity(self._domicilePlaces + [place]):
                self._domicilePlaces = self._domicilePlaces + [place]
                self.update_update_informations()
                placeAdded = True

        return placeAdded

    """remove methods"""
    def remove_place(self, placeId: str):
        """
            method used for remove a place from its placeId
            (the devices of the place are not changed: the program must give them another place)

                return:
                    bool (False if the class is locked or if the domicile does not have the place)
        """
        placeRemoved = False

        if self.readOnly == False:
            place = self.get_place(placeId)

            if place is not None:
                self._domicilePlaces = [keptPlace for keptPlace in self._domicilePlaces if keptPlace is not place]
                self.update_update_informations()
                placeRemoved = True

        return placeRemoved

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the saved places, called by __init_from_dict__ after the creation of the class

                return:
                    bool
        """
        return self.restore_places(data["domicilePlaces"])

    def restore_places(self, placesData: list):
        """
            method used for build again the places from their data (given by to_dict), an exception is raised if a data is bad

                return:
                    bool
        """
        places = []
        unknownPlacesClasses = {}

        if self.check_attribute_type_conformity(placesData, list) == False:
            raise TypeError("domicilePlaces must be list")

        for placeData in placesData:
            classesNames = placeData["placeClassesNames"]

            if self.check_attribute_type_conformity(classesNames, list) == False or all(self.check_attribute_type_conformity(name, str) for name in classesNames) == False:
                raise TypeError("placeClassesNames must be list of str")

            place = self.restore_place(classesNames, placeData["placeData"])
            places.append(place)

            if type(place).__name__ != classesNames[0]:
                unknownPlacesClasses[place.placeId] = classesNames.copy()

        if self.check_places_conformity(places) == False:
            raise TypeError("domicilePlaces must be list of conform and different Place")

        self._domicilePlaces = places
        self._unknownPlacesClasses = unknownPlacesClasses

        return True

    def restore_place(self, placeClassesNames: list, placeData: dict):
        """
            method used for build again one place, with the first of its classes which is known
            (the class of a mod which is disabled, or which fails, is replaced by its mother: a mod must not prevent the domicile from being loaded)

                return:
                    Place (an exception is raised if a data of the place is bad, or if no class is known)
        """
        place = None

        for placeClassName in placeClassesNames:
            placeClass = self.get_place_class(placeClassName)

            if placeClass is not None:
                try:
                    place = placeClass.__init_from_dict__(placeData)
                except Exception as error:
                    # a class of the core refuses only bad data: its mother must not hide the problem
                    if placeClass in (Place, Room, Exterior):
                        raise error

            if place is not None:
                break

        if place is None:
            raise ValueError("class of the place is unknown")

        return place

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
                    if key == "domicileName":
                        self.domicileName = updateData[key]
                        success = True

                    elif key == "domicilePlaces":
                        self.domicilePlaces = updateData[key]
                        success = True

                    elif key == "domicileFloorsCount":
                        self.domicileFloorsCount = updateData[key]
                        success = True

                    elif key == "domicileStatus":
                        self.domicileStatus = updateData[key]
                        success = True

                    elif key == "domicileLength":
                        self.domicileLength = updateData[key]
                        success = True

                    elif key == "domicileWidth":
                        self.domicileWidth = updateData[key]
                        success = True

                    elif key == "domicileHeight":
                        self.domicileHeight = updateData[key]
                        success = True

                    elif key == "domicilePlanFile":
                        self.domicilePlanFile = updateData[key]
                        success = True

                    elif key == "domicileModelFile":
                        self.domicileModelFile = updateData[key]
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
        domicilePlaces = []

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                for place in self._domicilePlaces:
                    classesNames = self.get_place_classes_names(place)

                    # place of a mod loaded with a mother of its class: the names of its real classes are kept
                    if place.placeId in self._unknownPlacesClasses and classesNames[0] in self._unknownPlacesClasses[place.placeId]:
                        classesNames = self._unknownPlacesClasses[place.placeId].copy()

                    domicilePlaces.append({
                        'placeClassesNames': classesNames,
                        'placeData': place.to_dict(excludeChecksum)
                    })

                data = {
                    'domicileId': self.domicileId,
                    'domicileName': self.domicileName,
                    'domicilePlaces': domicilePlaces,
                    'domicileFloorsCount': self.domicileFloorsCount,
                    'domicileStatus': self.domicileStatus,
                    'domicileLength': self.domicileLength,
                    'domicileWidth': self.domicileWidth,
                    'domicileHeight': self.domicileHeight,
                    'domicilePlanFile': self.domicilePlanFile,
                    'domicileModelFile': self.domicileModelFile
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
                    self.domicileName = data['domicileName']
                    self.restore_places(data['domicilePlaces'])
                    self.domicileFloorsCount = data['domicileFloorsCount']
                    self.domicileStatus = data['domicileStatus']
                    self.domicileLength = data['domicileLength']
                    self.domicileWidth = data['domicileWidth']
                    self.domicileHeight = data['domicileHeight']
                    self.domicilePlanFile = data['domicilePlanFile']
                    self.domicileModelFile = data['domicileModelFile']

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
                domicileId: {self.domicileId}\n\
                domicileName: {self.domicileName}\n\
                domicilePlaces: {[place.placeName for place in self._domicilePlaces]}\n\
                domicileFloorsCount: {self.domicileFloorsCount}\n\
                domicileStatus: {self.domicileStatus}\n\
                domicileLength: {self.domicileLength}\n\
                domicileWidth: {self.domicileWidth}\n\
                domicileHeight: {self.domicileHeight}\n\
                domicilePlanFile: {self.domicilePlanFile}\n\
                domicileModelFile: {self.domicileModelFile}\n")
        else:
            return NOT_CONFORM_TEXT
