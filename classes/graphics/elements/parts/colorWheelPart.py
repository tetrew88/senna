"""core imports"""
from classes.graphics.elements.parts.graphicPart import *

"""basic values"""
BASIC_DESCRIPTION = "instance of color wheel part"
BASIC_CLASS_DESCRIPTION = "part of a graphic element which draws a circle with all the colors"

class ColorWheelPart(GraphicPart):
    """
        part which draws a circle with all the colors in the center of its area: pure colors on the border, white in the center

            example: wheel of a ColorPicker
            (partColor is not used)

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

                color wheel part informations:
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ColorWheelPart)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ColorWheelPart)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ColorWheelPart)

                draw methods:
                    draw_part: method used for draw the wheel, it is kept in memory because it is heavy (return: None)
                    draw_wheel: method used by draw_part for draw the wheel in its picture (return: None)
    """

    # picture of the wheel, never saved
    _wheelPicture = None
    _wheelPictureSize = None

    def __init__(self, partColor: str = "#ffffff", partOpacity: int = 100, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "ColorWheelPart", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ColorWheelPart", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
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
        except Exception as error:
            raise error

    ###methods###
    """draw methods"""
    def draw_part(self, painter):
        """
            method used for draw the wheel, it is kept in memory because it is heavy

                return:
                    None
        """
        left, top, width, height = self.elementArea
        size = min(width, height)
        pixelRatio = QtTool.get_pixel_ratio(painter)

        # drawn again only if its size changes: the finger on the wheel stays smooth on a small computer
        if self._wheelPicture is None or self._wheelPictureSize != (size, pixelRatio):
            self._wheelPicture = QtTool.create_picture(size, size, self.draw_wheel, pixelRatio)
            self._wheelPictureSize = (size, pixelRatio)

        QtTool.draw_picture(painter, (left + (width - size) / 2, top + (height - size) / 2, size, size), self._wheelPicture, self.partOpacity)

    def draw_wheel(self, painter, width, height):
        """
            method used by draw_part for draw the wheel in its picture

                return:
                    None
        """
        QtTool.draw_color_wheel(painter, (width / 2, height / 2), min(width, height) / 2)
