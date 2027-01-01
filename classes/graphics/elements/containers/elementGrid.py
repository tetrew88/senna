"""extra import"""
import math

"""core imports"""
from globalValues import GRAPHIC_ICON_SIZE
from globalValues import MAX_GRAPHIC_SIZE
from classes.graphics.elements.containers.card import *

"""basic values"""
BASIC_DESCRIPTION = "instance of element grid"
BASIC_CLASS_DESCRIPTION = "card which grows with the number of its elements"

class ElementGrid(Card):
    """
        card of small elements: it takes more rows of the window if its elements need them:

            example of use (icons of the applications of the home page):
                grid = ElementGrid(elementName="applications", cardTitle="My applications", elementColumns=4, readOnly=False)
                grid.add_element(IconButton(elementName="music", inputText="Music", readOnly=False))

            heritage:
                MainClass
                GraphicElement
                GraphicContainer
                Card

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
                containerColumns: int
                containerSpacing: int
                containerColumnWidth: int
                containerRowHeight: int
                containerMaximumRowHeight: int
                cardTitle: str
                cardLightColor: str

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

                element grid informations:
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    containerColumns: number of columns, 0 if the elements choose their own place (int)
                    containerSpacing: space between the elements, in pixels (int)
                    containerColumnWidth: smallest width of a column in pixels: on a small screen, the container uses fewer columns (0: always containerColumns) (int)
                    containerRowHeight: smallest height of a row in pixels: on a small screen, the content of a window is then higher than the screen, the finger scrolls it (0: no limit) (int)
                    containerMaximumRowHeight: biggest height of a row in pixels: on a big screen, the elements stay at the top in place of being stretched (0: no limit) (int)
                    cardTitle: title of the card (str)
                    cardLightColor: color of the light in the card (empty: no light) (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ElementGrid)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ElementGrid)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ElementGrid)

                place methods:
                    get_rows_count: method used by the window for know how many rows the grid needs (return: int (never less than elementRows))
    """

    def __init__(self, cardTitle: str = "", cardLightColor: str = "", containerColumns: int = 6, containerSpacing: int = 12, containerColumnWidth: int = GRAPHIC_ICON_SIZE, containerRowHeight: int = GRAPHIC_ICON_SIZE, containerMaximumRowHeight: int = GRAPHIC_ICON_SIZE, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "ElementGrid", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ElementGrid", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            Card.__init__(self,
                          cardTitle=cardTitle,
                          cardLightColor=cardLightColor,
                          containerColumns=containerColumns,
                          containerSpacing=containerSpacing,
                          containerColumnWidth=containerColumnWidth,
                          containerRowHeight=containerRowHeight,
                          containerMaximumRowHeight=containerMaximumRowHeight,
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
    """place methods"""
    def get_rows_count(self, width, rowHeight):
        """
            method used by the window for know how many rows the grid needs

                return:
                    int (never less than elementRows)
        """
        rowsCount = self.elementRows
        left, top, contentWidth, contentHeight = self.get_content_area(width, 0)
        columnsCount = self.get_columns_count(contentWidth)

        if rowHeight > 0 and columnsCount > 0:
            cells = self.get_cells(columnsCount, (contentWidth + GraphicElement.scale(self.containerSpacing)) / columnsCount)
            gridRows = max([row + rows for column, row, columns, rows in cells.values()], default=1)
            # place taken by the title and the margins of the card, whatever its height
            borderHeight = MAX_GRAPHIC_SIZE - self.get_content_area(width, MAX_GRAPHIC_SIZE)[3]
            neededHeight = borderHeight + gridRows * GraphicElement.scale(self.containerRowHeight + self.containerSpacing) - GraphicElement.scale(self.containerSpacing)
            rowsCount = max(rowsCount, math.ceil(neededHeight / rowHeight))

        return rowsCount
