"""core imports"""
from globalValues import MAX_DOMICILE_NAME_LENGTH
from globalValues import MAX_DOMICILE_DIMENSION
from globalValues import MAX_DOMICILE_FILE_LENGTH
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of place"
BASIC_CLASS_DESCRIPTION = "class mother of all the places of a domicile"

class Place(MainClass):
    """
        class mother of all the places of a domicile (rooms, exteriors): it contains what they all have in common

            the place does not know its devices: each device keeps the placeId of its place
                (the link is written in only one place: the place and the device can not contradict each other)
                the place can change its name without losing its devices, its placeId does not change

            daughters:
                Room: room of the domicile, with its floor
                Exterior: place outside (garden, terrace...)

            example of mod, a new sort of place:
                class Boat(Place):
                    @property
                    def harbour(self):
                        return self.extraData.get("harbour", "")

                domicile.add_place(Boat(placeName="voilier", extraData={"harbour": "Brest"}))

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

                placeName: str
                placeType: str
                placeLength: float (in meters, None: unknown)
                placeWidth: float (in meters, None: unknown)
                placeHeight: float (in meters, None: unknown)
                placePlanFile: str
                placeModelFile: str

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Place)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Place)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Place)

                check methods:
                    check_placeName_conformity: method used for check the conformity of the placeName attribute (return: bool)
                    check_placeType_conformity: method used for check the conformity of the placeType attribute (return: bool)
                    check_placeLength_conformity: method used for check the conformity of the placeLength attribute (return: bool)
                    check_placeWidth_conformity: method used for check the conformity of the placeWidth attribute (return: bool)
                    check_placeHeight_conformity: method used for check the conformity of the placeHeight attribute (return: bool)
                    check_placePlanFile_conformity: method used for check the conformity of the placePlanFile attribute (return: bool)
                    check_placeModelFile_conformity: method used for check the conformity of the placeModelFile attribute (return: bool)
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

            (two places can have the same name, for example two bedrooms: only the placeId identifies a place)
            (a clone has a new placeId: it is another place, without the devices of the first one)
    """

    def __init__(self, placeName: str = "", placeType: str = "", placeLength: float = None, placeWidth: float = None, placeHeight: float = None, placePlanFile: str = "", placeModelFile: str = "", id: int = 0, readOnly: bool = True, classType: str = "Place", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Place", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if (placeLength is None or self.check_dimension_conformity(placeLength)) == False:
                raise TypeError("placeLength must be a number of meters bigger than 0, or None")

            if (placeWidth is None or self.check_dimension_conformity(placeWidth)) == False:
                raise TypeError("placeWidth must be a number of meters bigger than 0, or None")

            if (placeHeight is None or self.check_dimension_conformity(placeHeight)) == False:
                raise TypeError("placeHeight must be a number of meters bigger than 0, or None")

            if (placePlanFile == "" or self.check_file_conformity(placePlanFile)) == False:
                raise TypeError("placePlanFile must be the relative path of a file, or an empty text")

            if (placeModelFile == "" or self.check_file_conformity(placeModelFile)) == False:
                raise TypeError("placeModelFile must be the relative path of a file, or an empty text")

            if placeName == "" or self.check_name_conformity(placeName):
                if placeType == "" or self.check_name_conformity(placeType):
                    self._placeName = placeName
                    self._placeType = placeType
                    self._placeLength = self.convert_dimension(placeLength)
                    self._placeWidth = self.convert_dimension(placeWidth)
                    self._placeHeight = self.convert_dimension(placeHeight)
                    self._placePlanFile = placePlanFile
                    self._placeModelFile = placeModelFile
                else:
                    raise TypeError("placeType must be a short text without invisible character")
            else:
                raise TypeError("placeName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name or the type of a place: a text of 1 to 100 visible characters
            (the names are written in the logs: a line break would allow to write a false line)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if 0 < len(name) <= MAX_DOMICILE_NAME_LENGTH and name.isprintable() and name.strip() == name:
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_dimension_conformity(dimension):
        """
            method used for check if a value can be a dimension in meters: a number bigger than 0
            (python accepts True as a number: it is refused here, like the infinite)

                return:
                    bool
        """
        dimensionIsConform = False

        if MainClass.check_attribute_type_conformity(dimension, (int, float)) and MainClass.check_attribute_type_conformity(dimension, bool) == False:
            if 0 < dimension <= MAX_DOMICILE_DIMENSION:
                dimensionIsConform = True

        return dimensionIsConform

    @staticmethod
    def convert_dimension(dimension):
        """
            method used for convert a conform dimension in float: 4 and 4.0 are the same dimension

                return:
                    float (None if the dimension is unknown)
        """
        convertedDimension = None

        if dimension is not None:
            convertedDimension = float(dimension)

        return convertedDimension

    @staticmethod
    def check_file_conformity(filePath):
        """
            method used for check if a value can be the reference of a file: a relative path with "/", on all the computers ("plans/kitchen.svg")
            (only the reference is kept, never the content of the file: a domicile is sent on the network)
            (a domicile can be received from another computer: its path must not go out of the folder of the files, "/etc/..." and "../..." are refused)

                return:
                    bool
        """
        fileIsConform = False

        if MainClass.check_attribute_type_conformity(filePath, str):
            if 0 < len(filePath) <= MAX_DOMICILE_FILE_LENGTH and filePath.isprintable() and "\\" not in filePath and ":" not in filePath:
                fileIsConform = True

                # an empty part is a path which begins with "/", or a double "/"
                for part in filePath.split("/"):
                    if part.strip() in ("", ".", ".."):
                        fileIsConform = False
                        break

        return fileIsConform

    ###Properties###
    @property
    def placeId(self):
        return self.uuid

    @placeId.setter
    def placeId(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def placeName(self):
        return self._placeName

    @placeName.setter
    def placeName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._placeName = value
                self.update_update_informations()
            else:
                raise TypeError("placeName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeType(self):
        return self._placeType

    @placeType.setter
    def placeType(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._placeType = value
                self.update_update_informations()
            else:
                raise TypeError("placeType must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeLength(self):
        return self._placeLength

    @placeLength.setter
    def placeLength(self, value):
        if self.readOnly == False:
            if value is None or self.check_dimension_conformity(value):
                self._placeLength = self.convert_dimension(value)
                self.update_update_informations()
            else:
                raise TypeError("placeLength must be a number of meters bigger than 0, or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeWidth(self):
        return self._placeWidth

    @placeWidth.setter
    def placeWidth(self, value):
        if self.readOnly == False:
            if value is None or self.check_dimension_conformity(value):
                self._placeWidth = self.convert_dimension(value)
                self.update_update_informations()
            else:
                raise TypeError("placeWidth must be a number of meters bigger than 0, or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeHeight(self):
        return self._placeHeight

    @placeHeight.setter
    def placeHeight(self, value):
        if self.readOnly == False:
            if value is None or self.check_dimension_conformity(value):
                self._placeHeight = self.convert_dimension(value)
                self.update_update_informations()
            else:
                raise TypeError("placeHeight must be a number of meters bigger than 0, or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeSurface(self):
        surface = None

        if self.placeLength is not None and self.placeWidth is not None:
            surface = round(self.placeLength * self.placeWidth, 2)

        return surface

    @placeSurface.setter
    def placeSurface(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def placeVolume(self):
        volume = None

        if self.placeSurface is not None and self.placeHeight is not None:
            volume = round(self.placeLength * self.placeWidth * self.placeHeight, 2)

        return volume

    @placeVolume.setter
    def placeVolume(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def placePlanFile(self):
        return self._placePlanFile

    @placePlanFile.setter
    def placePlanFile(self, value):
        if self.readOnly == False:
            if value == "" or self.check_file_conformity(value):
                self._placePlanFile = value
                self.update_update_informations()
            else:
                raise TypeError("placePlanFile must be the relative path of a file, or an empty text")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeModelFile(self):
        return self._placeModelFile

    @placeModelFile.setter
    def placeModelFile(self, value):
        if self.readOnly == False:
            if value == "" or self.check_file_conformity(value):
                self._placeModelFile = value
                self.update_update_informations()
            else:
                raise TypeError("placeModelFile must be the relative path of a file, or an empty text")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_placeName_conformity(self):
        """
            method used for check the placeName attribute conformity

                return:
                    bool
        """
        placeNameIsConform = False

        if self.placeName == "" or self.check_name_conformity(self.placeName):
            placeNameIsConform = True

        return placeNameIsConform

    def check_placeType_conformity(self):
        """
            method used for check the placeType attribute conformity

                return:
                    bool
        """
        placeTypeIsConform = False

        if self.placeType == "" or self.check_name_conformity(self.placeType):
            placeTypeIsConform = True

        return placeTypeIsConform

    def check_placeLength_conformity(self):
        """
            method used for check the placeLength attribute conformity

                return:
                    bool
        """
        placeLengthIsConform = False

        if self.placeLength is None or self.check_dimension_conformity(self.placeLength):
            placeLengthIsConform = True

        return placeLengthIsConform

    def check_placeWidth_conformity(self):
        """
            method used for check the placeWidth attribute conformity

                return:
                    bool
        """
        placeWidthIsConform = False

        if self.placeWidth is None or self.check_dimension_conformity(self.placeWidth):
            placeWidthIsConform = True

        return placeWidthIsConform

    def check_placeHeight_conformity(self):
        """
            method used for check the placeHeight attribute conformity

                return:
                    bool
        """
        placeHeightIsConform = False

        if self.placeHeight is None or self.check_dimension_conformity(self.placeHeight):
            placeHeightIsConform = True

        return placeHeightIsConform

    def check_placePlanFile_conformity(self):
        """
            method used for check the placePlanFile attribute conformity

                return:
                    bool
        """
        placePlanFileIsConform = False

        if self.placePlanFile == "" or self.check_file_conformity(self.placePlanFile):
            placePlanFileIsConform = True

        return placePlanFileIsConform

    def check_placeModelFile_conformity(self):
        """
            method used for check the placeModelFile attribute conformity

                return:
                    bool
        """
        placeModelFileIsConform = False

        if self.placeModelFile == "" or self.check_file_conformity(self.placeModelFile):
            placeModelFileIsConform = True

        return placeModelFileIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_placeName_conformity()
                    and self.check_placeType_conformity()
                    and self.check_placeLength_conformity()
                    and self.check_placeWidth_conformity()
                    and self.check_placeHeight_conformity()
                    and self.check_placePlanFile_conformity()
                    and self.check_placeModelFile_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """have methods"""
    def have_type(self, placeType: str):
        """
            method used for check if the place has a specific type

                example:
                    place.have_type(ROOM_TYPE_KITCHEN)

                return:
                    bool
        """
        haveType = False

        if self.placeType == placeType:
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
                    if key == "placeName":
                        self.placeName = updateData[key]
                        success = True

                    elif key == "placeType":
                        self.placeType = updateData[key]
                        success = True

                    elif key == "placeLength":
                        self.placeLength = updateData[key]
                        success = True

                    elif key == "placeWidth":
                        self.placeWidth = updateData[key]
                        success = True

                    elif key == "placeHeight":
                        self.placeHeight = updateData[key]
                        success = True

                    elif key == "placePlanFile":
                        self.placePlanFile = updateData[key]
                        success = True

                    elif key == "placeModelFile":
                        self.placeModelFile = updateData[key]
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
                    'placeId': self.placeId,
                    'placeName': self.placeName,
                    'placeType': self.placeType,
                    'placeLength': self.placeLength,
                    'placeWidth': self.placeWidth,
                    'placeHeight': self.placeHeight,
                    'placePlanFile': self.placePlanFile,
                    'placeModelFile': self.placeModelFile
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
                    self.placeName = data['placeName']
                    self.placeType = data['placeType']
                    self.placeLength = data['placeLength']
                    self.placeWidth = data['placeWidth']
                    self.placeHeight = data['placeHeight']
                    self.placePlanFile = data['placePlanFile']
                    self.placeModelFile = data['placeModelFile']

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
                placeId: {self.placeId}\n\
                placeName: {self.placeName}\n\
                placeType: {self.placeType}\n\
                placeLength: {self.placeLength}\n\
                placeWidth: {self.placeWidth}\n\
                placeHeight: {self.placeHeight}\n\
                placePlanFile: {self.placePlanFile}\n\
                placeModelFile: {self.placeModelFile}\n")
        else:
            return NOT_CONFORM_TEXT
