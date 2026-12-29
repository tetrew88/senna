"""core imports"""
from globalValues import GRAPHIC_ALIGNMENTS
from classes.graphics.elements.parts.graphicPart import *

"""basic values"""
BASIC_DESCRIPTION = "instance of text part"
BASIC_CLASS_DESCRIPTION = "part of a graphic element which shows a text"

class TextPart(GraphicPart):
    """
        part which shows a text on one line:

            example of use, in the create_parts of an element:
                self.add_part("text", "TextPart", partText="hello", partSize="title")

            heritage:
                MainClass
                GraphicElement
                GraphicPart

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

                text part informations:
                    partText: text shown (str)
                    partSize: name of the size of the letters in the theme (text, smallText, title, bigText) (str)
                    partFont: name of the font in the theme (text, title, icon) (str)
                    partAlignment: place of the text in its area: left, center or right (str)
                    partIsBold: allow to know if the letters are bold (bool)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    partColor: color of the part: name of a color of the theme, or #rrggbb (str)
                    partOpacity: opacity of the part, from 0 (invisible) to 100 (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: TextPart)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: TextPart)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: TextPart)

                check methods:
                    check_partText_conformity: method used for check the partText attribute conformity (return: bool)
                    check_partSize_conformity: method used for check the partSize attribute conformity (return: bool)
                    check_partFont_conformity: method used for check the partFont attribute conformity (return: bool)
                    check_partAlignment_conformity: method used for check the partAlignment attribute conformity (return: bool)
                    check_partIsBold_conformity: method used for check the partIsBold attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                draw methods:
                    draw_part: method used for draw the text (return: None)
                    get_letter_size: method used for get the size of the letters in pixels (return: int or float)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, partText: str = "", partSize: str = "text", partFont: str = "text", partAlignment: str = "left", partIsBold: bool = False, partColor: str = "text", partOpacity: int = 100, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "TextPart", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "TextPart", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicPart.__init__(self,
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

            if self.check_attribute_type_conformity(partText, str):
                if self.check_attribute_type_conformity(partSize, str):
                    if self.check_attribute_type_conformity(partFont, str):
                        if partAlignment in GRAPHIC_ALIGNMENTS:
                            if self.check_attribute_type_conformity(partIsBold, bool):
                                self._partText = partText
                                self._partSize = partSize
                                self._partFont = partFont
                                self._partAlignment = partAlignment
                                self._partIsBold = partIsBold
                            else:
                                raise TypeError("partIsBold must be bool")
                        else:
                            raise TypeError("partAlignment must be left, center or right")
                    else:
                        raise TypeError("partFont must be str")
                else:
                    raise TypeError("partSize must be str")
            else:
                raise TypeError("partText must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def partText(self):
        return self._partText

    @partText.setter
    def partText(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._partText = value
                self.update_update_informations()
            else:
                raise TypeError("partText must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def partSize(self):
        return self._partSize

    @partSize.setter
    def partSize(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._partSize = value
                self.update_update_informations()
            else:
                raise TypeError("partSize must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def partFont(self):
        return self._partFont

    @partFont.setter
    def partFont(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._partFont = value
                self.update_update_informations()
            else:
                raise TypeError("partFont must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def partAlignment(self):
        return self._partAlignment

    @partAlignment.setter
    def partAlignment(self, value):
        if self.readOnly == False:
            if value in GRAPHIC_ALIGNMENTS:
                self._partAlignment = value
                self.update_update_informations()
            else:
                raise TypeError("partAlignment must be left, center or right")
        else:
            raise PermissionError("readOnly class")

    @property
    def partIsBold(self):
        return self._partIsBold

    @partIsBold.setter
    def partIsBold(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._partIsBold = value
                self.update_update_informations()
            else:
                raise TypeError("partIsBold must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_partText_conformity(self):
        """
            method used for check the partText attribute conformity

                return:
                    bool
        """
        partTextIsConform = False

        if self.check_attribute_type_conformity(self.partText, str):
            partTextIsConform = True

        return partTextIsConform

    def check_partSize_conformity(self):
        """
            method used for check the partSize attribute conformity

                return:
                    bool
        """
        partSizeIsConform = False

        if self.check_attribute_type_conformity(self.partSize, str):
            partSizeIsConform = True

        return partSizeIsConform

    def check_partFont_conformity(self):
        """
            method used for check the partFont attribute conformity

                return:
                    bool
        """
        partFontIsConform = False

        if self.check_attribute_type_conformity(self.partFont, str):
            partFontIsConform = True

        return partFontIsConform

    def check_partAlignment_conformity(self):
        """
            method used for check the partAlignment attribute conformity

                return:
                    bool
        """
        partAlignmentIsConform = False

        if self.partAlignment in GRAPHIC_ALIGNMENTS:
            partAlignmentIsConform = True

        return partAlignmentIsConform

    def check_partIsBold_conformity(self):
        """
            method used for check the partIsBold attribute conformity

                return:
                    bool
        """
        partIsBoldIsConform = False

        if self.check_attribute_type_conformity(self.partIsBold, bool):
            partIsBoldIsConform = True

        return partIsBoldIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicPart.check_attributes_conformity(self):
            if all([self.check_partText_conformity(),
                    self.check_partSize_conformity(),
                    self.check_partFont_conformity(),
                    self.check_partAlignment_conformity(),
                    self.check_partIsBold_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """draw methods"""
    def draw_part(self, painter):
        """
            method used for draw the text

                return:
                    None
        """
        theme = GraphicElement.get_graphic_theme()
        QtTool.draw_text(painter, self.elementArea, self.partText, self.get_theme_color(self.partColor), self.get_letter_size(), theme.get_font_families(self.partFont), self.partIsBold, self.partAlignment, self.partOpacity)

    def get_letter_size(self):
        """
            method used for get the size of the letters in pixels

                return:
                    int or float
        """
        return GraphicElement.get_theme_size(self.partSize)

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
                for key in ["partText", "partSize", "partFont", "partAlignment", "partIsBold"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicPart.update(self, updateData):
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
            superData = GraphicPart.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'partText': self.partText,
                    'partSize': self.partSize,
                    'partFont': self.partFont,
                    'partAlignment': self.partAlignment,
                    'partIsBold': self.partIsBold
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
                    self.partText = data['partText']
                    self.partSize = data['partSize']
                    self.partFont = data['partFont']
                    self.partAlignment = data['partAlignment']
                    self.partIsBold = data['partIsBold']

                    if GraphicPart.from_dict(self, data):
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
            return (f"{GraphicPart.__str__(self)}\
                partText: {self.partText}\n\
                partSize: {self.partSize}\n\
                partFont: {self.partFont}\n\
                partAlignment: {self.partAlignment}\n\
                partIsBold: {self.partIsBold}\n")
        else:
            return NOT_CONFORM_TEXT
