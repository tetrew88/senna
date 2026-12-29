"""core imports"""
from globalValues import GRAPHIC_THEME_RADIUS
from classes.graphics.elements.parts.graphicPart import *

"""basic values"""
BASIC_DESCRIPTION = "instance of background part"
BASIC_CLASS_DESCRIPTION = "part of a graphic element which draws its background"

class BackgroundPart(GraphicPart):
    """
        part which draws the background of an element:

            the color changes softly from partColor (top) to partSecondColor (bottom)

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
                partSecondColor: str
                partRadius: int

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

                background part informations:
                    partSecondColor: color of the bottom of the part (empty: only partColor is used) (str)
                    partRadius: size of the rounded corners in pixels, GRAPHIC_THEME_RADIUS for use the size of the theme (int)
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: BackgroundPart)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: BackgroundPart)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: BackgroundPart)

                check methods:
                    check_partSecondColor_conformity: method used for check the partSecondColor attribute conformity (return: bool)
                    check_partRadius_conformity: method used for check the partRadius attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                draw methods:
                    draw_part: method used for draw the background (return: None)
                    get_radius: method used for get the size of the rounded corners: never more than the half of the part (return: int or float)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, partSecondColor: str = "", partRadius: int = GRAPHIC_THEME_RADIUS, partColor: str = "card", partOpacity: int = 100, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "BackgroundPart", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "BackgroundPart", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if GraphicElement.check_color_name_conformity(partSecondColor):
                if partRadius == GRAPHIC_THEME_RADIUS or (QtTool.check_number_conformity(partRadius) and partRadius >= 0):
                    self._partSecondColor = partSecondColor
                    self._partRadius = partRadius
                else:
                    raise TypeError("partRadius must be a positive number, or GRAPHIC_THEME_RADIUS")
            else:
                raise TypeError("partSecondColor must be the name of a color of the theme or #rrggbb")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def partSecondColor(self):
        return self._partSecondColor

    @partSecondColor.setter
    def partSecondColor(self, value):
        if self.readOnly == False:
            if GraphicElement.check_color_name_conformity(value):
                self._partSecondColor = value
                self.update_update_informations()
            else:
                raise TypeError("partSecondColor must be the name of a color of the theme or #rrggbb")
        else:
            raise PermissionError("readOnly class")

    @property
    def partRadius(self):
        return self._partRadius

    @partRadius.setter
    def partRadius(self, value):
        if self.readOnly == False:
            if value == GRAPHIC_THEME_RADIUS or (QtTool.check_number_conformity(value) and value >= 0):
                self._partRadius = value
                self.update_update_informations()
            else:
                raise TypeError("partRadius must be a positive number, or GRAPHIC_THEME_RADIUS")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_partSecondColor_conformity(self):
        """
            method used for check the partSecondColor attribute conformity

                return:
                    bool
        """
        partSecondColorIsConform = False

        if GraphicElement.check_color_name_conformity(self.partSecondColor):
            partSecondColorIsConform = True

        return partSecondColorIsConform

    def check_partRadius_conformity(self):
        """
            method used for check the partRadius attribute conformity

                return:
                    bool
        """
        partRadiusIsConform = False

        if self.partRadius == GRAPHIC_THEME_RADIUS or (QtTool.check_number_conformity(self.partRadius) and self.partRadius >= 0):
            partRadiusIsConform = True

        return partRadiusIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicPart.check_attributes_conformity(self):
            if all([self.check_partSecondColor_conformity(),
                    self.check_partRadius_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """draw methods"""
    def draw_part(self, painter):
        """
            method used for draw the background

                return:
                    None
        """
        secondColor = ""

        if self.partSecondColor != "":
            secondColor = self.get_theme_color(self.partSecondColor)

        QtTool.draw_rectangle(painter, self.elementArea, self.get_theme_color(self.partColor), secondColor, self.get_radius(), self.partOpacity)

    def get_radius(self):
        """
            method used for get the size of the rounded corners: never more than the half of the part

                return:
                    int or float
        """
        radius = self.partRadius

        if radius == GRAPHIC_THEME_RADIUS:
            radius = GraphicElement.get_theme_size("radius")

        return min(radius, self.elementArea[2] / 2, self.elementArea[3] / 2)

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
                for key in ["partSecondColor", "partRadius"]:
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
                    'partSecondColor': self.partSecondColor,
                    'partRadius': self.partRadius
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
                    self.partSecondColor = data['partSecondColor']
                    self.partRadius = data['partRadius']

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
                partSecondColor: {self.partSecondColor}\n\
                partRadius: {self.partRadius}\n")
        else:
            return NOT_CONFORM_TEXT
