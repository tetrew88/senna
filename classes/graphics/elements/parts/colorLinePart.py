"""core imports"""
from classes.graphics.elements.parts.backgroundPart import *

"""basic values"""
BASIC_DESCRIPTION = "instance of color line part"
BASIC_CLASS_DESCRIPTION = "part of a graphic element which draws a line whose color changes"

class ColorLinePart(BackgroundPart):
    """
        part which draws a line whose color changes softly from the left (partColor) to the right (partSecondColor):

            example: brightness of a ColorPicker

            heritage:
                MainClass
                GraphicElement
                GraphicPart
                BackgroundPart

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

                color line part informations:
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    partColor: color of the part: name of a color of the theme, or #rrggbb (str)
                    partOpacity: opacity of the part, from 0 (invisible) to 100 (int)
                    partSecondColor: color of the right of the line (empty: only partColor is used) (str)
                    partRadius: size of the rounded corners in pixels, GRAPHIC_THEME_RADIUS for use the size of the theme (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ColorLinePart)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ColorLinePart)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ColorLinePart)

                draw methods:
                    draw_part: method used for draw the line (return: None)
    """

    def __init__(self, partSecondColor: str = "", partRadius: int = GRAPHIC_THEME_RADIUS, partColor: str = "#000000", partOpacity: int = 100, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "ColorLinePart", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ColorLinePart", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            BackgroundPart.__init__(self,
                                    partSecondColor=partSecondColor,
                                    partRadius=partRadius,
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
        except Exception as error:
            raise error

    ###methods###
    """draw methods"""
    def draw_part(self, painter):
        """
            method used for draw the line

                return:
                    None
        """
        secondColor = self.partSecondColor

        if secondColor != "":
            secondColor = self.get_theme_color(secondColor)

        QtTool.draw_rectangle(painter, self.elementArea, self.get_theme_color(self.partColor), secondColor, self.get_radius(), self.partOpacity, isHorizontal=True)
