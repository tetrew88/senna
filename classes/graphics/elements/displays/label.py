"""core imports"""
from globalValues import GRAPHIC_ALIGNMENTS
from classes.graphics.elements.displays.graphicDisplay import *

"""basic values"""
BASIC_DESCRIPTION = "instance of label"
BASIC_CLASS_DESCRIPTION = "text of a window"

class Label(GraphicDisplay):
    """
        text on one line:

            example of use:
                Label(elementName="title", displayText="Kitchen", labelSize="title", readOnly=False)

            heritage:
                MainClass
                GraphicElement
                GraphicDisplay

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
                displayText: str
                labelSize: str
                labelColor: str
                labelAlignment: str
                labelIsBold: bool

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

                label informations:
                    labelSize: name of the size of the letters in the theme (text, smallText, title, bigText) (str)
                    labelColor: color of the text (str)
                    labelAlignment: place of the text: left, center or right (str)
                    labelIsBold: allow to know if the letters are bold (bool)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    displayText: text shown by the element (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Label)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Label)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Label)

                check methods:
                    check_labelSize_conformity: method used for check the labelSize attribute conformity (return: bool)
                    check_labelColor_conformity: method used for check the labelColor attribute conformity (return: bool)
                    check_labelAlignment_conformity: method used for check the labelAlignment attribute conformity (return: bool)
                    check_labelIsBold_conformity: method used for check the labelIsBold attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                parts methods:
                    create_parts: method used for create the text (return: None)
                    place_parts: method used for give its values to the text (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, labelSize: str = "text", labelColor: str = "text", labelAlignment: str = "left", labelIsBold: bool = False, displayText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "Label", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Label", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicDisplay.__init__(self,
                                    displayText=displayText,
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

            if self.check_attribute_type_conformity(labelSize, str):
                if GraphicElement.check_color_name_conformity(labelColor):
                    if labelAlignment in GRAPHIC_ALIGNMENTS:
                        if self.check_attribute_type_conformity(labelIsBold, bool):
                            self._labelSize = labelSize
                            self._labelColor = labelColor
                            self._labelAlignment = labelAlignment
                            self._labelIsBold = labelIsBold
                        else:
                            raise TypeError("labelIsBold must be bool")
                    else:
                        raise TypeError("labelAlignment must be left, center or right")
                else:
                    raise TypeError("labelColor must be the name of a color of the theme or #rrggbb")
            else:
                raise TypeError("labelSize must be str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def labelSize(self):
        return self._labelSize

    @labelSize.setter
    def labelSize(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._labelSize = value
                self.update_update_informations()
            else:
                raise TypeError("labelSize must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def labelColor(self):
        return self._labelColor

    @labelColor.setter
    def labelColor(self, value):
        if self.readOnly == False:
            if GraphicElement.check_color_name_conformity(value):
                self._labelColor = value
                self.update_update_informations()
            else:
                raise TypeError("labelColor must be the name of a color of the theme or #rrggbb")
        else:
            raise PermissionError("readOnly class")

    @property
    def labelAlignment(self):
        return self._labelAlignment

    @labelAlignment.setter
    def labelAlignment(self, value):
        if self.readOnly == False:
            if value in GRAPHIC_ALIGNMENTS:
                self._labelAlignment = value
                self.update_update_informations()
            else:
                raise TypeError("labelAlignment must be left, center or right")
        else:
            raise PermissionError("readOnly class")

    @property
    def labelIsBold(self):
        return self._labelIsBold

    @labelIsBold.setter
    def labelIsBold(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._labelIsBold = value
                self.update_update_informations()
            else:
                raise TypeError("labelIsBold must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_labelSize_conformity(self):
        """
            method used for check the labelSize attribute conformity

                return:
                    bool
        """
        labelSizeIsConform = False

        if self.check_attribute_type_conformity(self.labelSize, str):
            labelSizeIsConform = True

        return labelSizeIsConform

    def check_labelColor_conformity(self):
        """
            method used for check the labelColor attribute conformity

                return:
                    bool
        """
        labelColorIsConform = False

        if GraphicElement.check_color_name_conformity(self.labelColor):
            labelColorIsConform = True

        return labelColorIsConform

    def check_labelAlignment_conformity(self):
        """
            method used for check the labelAlignment attribute conformity

                return:
                    bool
        """
        labelAlignmentIsConform = False

        if self.labelAlignment in GRAPHIC_ALIGNMENTS:
            labelAlignmentIsConform = True

        return labelAlignmentIsConform

    def check_labelIsBold_conformity(self):
        """
            method used for check the labelIsBold attribute conformity

                return:
                    bool
        """
        labelIsBoldIsConform = False

        if self.check_attribute_type_conformity(self.labelIsBold, bool):
            labelIsBoldIsConform = True

        return labelIsBoldIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicDisplay.check_attributes_conformity(self):
            if all([self.check_labelSize_conformity(),
                    self.check_labelColor_conformity(),
                    self.check_labelAlignment_conformity(),
                    self.check_labelIsBold_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """parts methods"""
    def create_parts(self):
        """
            method used for create the text

                return:
                    None
        """
        self.add_part("text", "TextPart")

    def place_parts(self, width, height):
        """
            method used for give its values to the text

                return:
                    None
        """
        self.get_part("text").update({"elementArea": [0, 0, width, height], "partText": self.displayText, "partSize": self.labelSize, "partColor": self.labelColor, "partAlignment": self.labelAlignment, "partIsBold": self.labelIsBold})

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
                for key in ["labelSize", "labelColor", "labelAlignment", "labelIsBold"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicDisplay.update(self, updateData):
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
            superData = GraphicDisplay.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'labelSize': self.labelSize,
                    'labelColor': self.labelColor,
                    'labelAlignment': self.labelAlignment,
                    'labelIsBold': self.labelIsBold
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
                    self.labelSize = data['labelSize']
                    self.labelColor = data['labelColor']
                    self.labelAlignment = data['labelAlignment']
                    self.labelIsBold = data['labelIsBold']

                    if GraphicDisplay.from_dict(self, data):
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
            return (f"{GraphicDisplay.__str__(self)}\
                labelSize: {self.labelSize}\n\
                labelColor: {self.labelColor}\n\
                labelAlignment: {self.labelAlignment}\n\
                labelIsBold: {self.labelIsBold}\n")
        else:
            return NOT_CONFORM_TEXT
