"""core imports"""
from globalValues import GRAPHIC_VECTOR_EXTENSION
from classes.graphics.elements.parts.textPart import *

"""basic values"""
BASIC_DESCRIPTION = "instance of icon part"
BASIC_CLASS_DESCRIPTION = "part of a graphic element which shows an icon"

class IconPart(TextPart):
    """
        part which shows an icon: a character, or a picture:

            examples:
                IconPart(partText="\u2600")                 (character: a sun)
                IconPart(partPicturePath="data/sun.png")    (file .png, .jpg...)
                IconPart(partPicturePath=GraphicElement.get_icon_path("moon"), partColor="accent")    (file .svg: it takes the color of the part)

            heritage:
                MainClass
                GraphicElement
                GraphicPart
                TextPart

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

                elementName: str
                elementArea: list
                elementColumns: int
                elementRows: int
                elementIsVisible: bool
                elementIsEnabled: bool
                partColor: str
                partOpacity: int
                partText: str
                partSize: str
                partFont: str
                partAlignment: str
                partIsBold: bool
                partPicturePath: str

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

                icon part informations:
                    partPicturePath: path of a picture, used in place of the character (str)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    partColor: color of the part: name of a color of the theme, or #rrggbb (str)
                    partOpacity: opacity of the part, from 0 (invisible) to 100 (int)
                    partText: text shown (str)
                    partSize: name of the size of the letters in the theme (text, smallText, title, bigText) (str)
                    partFont: name of the font in the theme (text, title, icon) (str)
                    partAlignment: place of the text in its area: left, center or right (str)
                    partIsBold: allow to know if the letters are bold (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: IconPart)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: IconPart)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: IconPart)

                check methods:
                    check_partPicturePath_conformity: method used for check the partPicturePath attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                draw methods:
                    draw_part: method used for draw the picture, or the character if there is no picture (return: None)
                    get_picture_area: method used for get the biggest square in the center of the area: the picture keeps its shape (return: tuple)
                    get_letter_size: method used for get the size of the character: it fills the area (return: int or float)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # picture already read, never saved
    _loadedPicture = None
    _loadedPicturePath = ""

    def __init__(self, partPicturePath: str = "", partText: str = "", partSize: str = "text", partFont: str = "icon", partAlignment: str = "center", partIsBold: bool = False, partColor: str = "text", partOpacity: int = 100, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "IconPart", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "IconPart", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            TextPart.__init__(self,
                              partText=partText,
                              partSize=partSize,
                              partFont=partFont,
                              partAlignment=partAlignment,
                              partIsBold=partIsBold,
                              partColor=partColor,
                              partOpacity=partOpacity,
                              elementName=elementName,
                              elementArea=elementArea,
                              elementColumns=elementColumns,
                              elementRows=elementRows,
                              elementIsVisible=elementIsVisible,
                              elementIsEnabled=elementIsEnabled,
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

            if self.check_attribute_type_conformity(partPicturePath, str):
                self._partPicturePath = partPicturePath
            else:
                raise TypeError("partPicturePath must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def partPicturePath(self):
        return self._partPicturePath

    @partPicturePath.setter
    def partPicturePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._partPicturePath = value
                self.update_update_informations()
            else:
                raise TypeError("partPicturePath must be str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_partPicturePath_conformity(self):
        """
            method used for check the partPicturePath attribute conformity

                return:
                    bool
        """
        partPicturePathIsConform = False

        if self.check_attribute_type_conformity(self.partPicturePath, str):
            partPicturePathIsConform = True

        return partPicturePathIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if TextPart.check_attributes_conformity(self):
            if all([self.check_partPicturePath_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """draw methods"""
    def draw_part(self, painter):
        """
            method used for draw the picture, or the character if there is no picture

                return:
                    None
        """
        if self.partPicturePath != "":
            if self.partPicturePath.lower().endswith(GRAPHIC_VECTOR_EXTENSION):
                color = self.get_theme_color(self.partColor)

                # read again only if the color changed: it is written in the picture
                if self._loadedPicturePath != (self.partPicturePath, color):
                    self._loadedPicture = QtTool.load_vector_picture(self.partPicturePath, color)
                    self._loadedPicturePath = (self.partPicturePath, color)

                QtTool.draw_vector_picture(painter, self.get_picture_area(), self._loadedPicture, self.partOpacity)
            else:
                # the file is read only one time
                if self._loadedPicturePath != self.partPicturePath:
                    self._loadedPicture = QtTool.load_picture(self.partPicturePath)
                    self._loadedPicturePath = self.partPicturePath

                QtTool.draw_picture(painter, self.get_picture_area(), self._loadedPicture, self.partOpacity)
        else:
            TextPart.draw_part(self, painter)

    def get_picture_area(self):
        """
            method used for get the biggest square in the center of the area: the picture keeps its shape

                return:
                    tuple
        """
        left, top, width, height = self.elementArea
        size = min(width, height)

        return (left + (width - size) / 2, top + (height - size) / 2, size, size)

    def get_letter_size(self):
        """
            method used for get the size of the character: it fills the area

                return:
                    int or float
        """
        return min(self.elementArea[2], self.elementArea[3]) * 0.75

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
                for key in ["partPicturePath"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if TextPart.update(self, updateData):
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
            superData = TextPart.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'partPicturePath': self.partPicturePath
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
                    self.partPicturePath = data['partPicturePath']

                    if TextPart.from_dict(self, data):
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
            return (f"{TextPart.__str__(self)}\
                partPicturePath: {self.partPicturePath}\n")
        else:
            return NOT_CONFORM_TEXT
