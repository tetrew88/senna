"""core imports"""
from globalValues import TOUCH_MOVEMENT_DISTANCE
from classes.graphics.elements.inputs.graphicInput import *

"""basic values"""
BASIC_DESCRIPTION = "instance of top panel handle"
BASIC_CLASS_DESCRIPTION = "small line at the top of the window: the finger pulls it down, or touches it, for open the panel"

class TopPanelHandle(GraphicInput):
    """
        small line at the top of the window: the finger pulls it down, or touches it, for open the panel:

            the changeMethod receives True one time by movement, see set_top_panel_method of PagedWindow

            heritage:
                MainClass
                GraphicElement
                GraphicInput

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
                inputText: str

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

                top panel handle informations:
                    inputText: text which explains the element to the user (str)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: TopPanelHandle)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: TopPanelHandle)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: TopPanelHandle)

                parts methods:
                    create_parts: method used for create the line (return: None)
                    place_parts: method used for place the line at the top: the place under it can also be touched (return: None)

                touch methods:
                    on_press: method called when the finger arrives (return: None)
                    on_drag: method called at each movement: the panel opens when the finger goes down (return: None)
                    on_release: method called when the finger leaves (return: None)
                    on_tap: method called after a short touch (return: None)
    """

    # place where the finger arrived (None: no movement in progress), never saved
    _startPoint = None

    def __init__(self, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "TopPanelHandle", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "TopPanelHandle", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            GraphicInput.__init__(self,
                                  inputText=inputText,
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
    """parts methods"""
    def create_parts(self):
        """
            method used for create the line

                return:
                    None
        """
        self.add_part("line", "BackgroundPart", partColor="text", partOpacity=45)

    def place_parts(self, width, height):
        """
            method used for place the line at the top: the place under it can also be touched

                return:
                    None
        """
        lineHeight = height / 4
        self.get_part("line").update({"elementArea": [width * 0.2, lineHeight, width * 0.6, lineHeight], "partRadius": lineHeight / 2})

    """touch methods"""
    def on_press(self, point: tuple):
        """
            method called when the finger arrives

                return:
                    None
        """
        self._startPoint = point

    def on_drag(self, point: tuple):
        """
            method called at each movement: the panel opens when the finger goes down

                return:
                    None
        """
        if self._startPoint is not None and point[1] - self._startPoint[1] >= TOUCH_MOVEMENT_DISTANCE:
            # only one time by movement
            self._startPoint = None
            self.give_change(True)

    def on_release(self, point: tuple):
        """
            method called when the finger leaves

                return:
                    None
        """
        self._startPoint = None

    def on_tap(self, point: tuple):
        """
            method called after a short touch

                return:
                    None
        """
        self.give_change(True)
