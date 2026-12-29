"""extra import"""
import math

"""core imports"""
from globalValues import MAX_GRAPHIC_SIZE
from globalValues import MINIMUM_TOUCH_SIZE
from globalValues import TOUCH_DRAG
from globalValues import TOUCH_LONG_PRESS
from globalValues import TOUCH_LONG_PRESS_DURATION
from globalValues import TOUCH_MOVEMENT_DISTANCE
from globalValues import TOUCH_SWIPE_DISTANCE
from globalValues import TOUCH_SWIPE_DURATION
from globalValues import TOUCH_SWIPES
from globalValues import TOUCH_TAP
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of touch tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a touch tool"

class TouchTool(Tool):
    """
        class contained all basic information/functionality of a touch tool: it recognizes the gestures of a finger on a touch screen:

            example of use:
                TouchTool.get_gesture((10, 10), (12, 11), 0.1) -> "tap"
                TouchTool.get_gesture((10, 10), (200, 15), 0.2) -> "swipeRight"

            gestures (see the touch values of globalValues.py):
                tap: short touch, without movement
                longPress: long touch, without movement
                swipeLeft, swipeRight, swipeUp, swipeDown: quick movement in a direction
                drag: slow movement (example: move an icon)

            a point is (x, y) in pixels, y goes to the bottom
            (the tool only calculates: QtTool listens the screen, see listen_touch)

            heritage:
                MainClass
                Tool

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

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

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

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str: touchTool)
                    toolName: name of the tool (str: TouchTool)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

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

            attributes shared by all the instances:
                authorizationsPath: path of the file which keeps the authorizations, see set_authorizations_path (str ("": file in the folder of the user))
                authorizationsLock: lock of this file, for the threads of the program (threading.RLock)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: TouchTool)
                        __init_from_json__: method used for initialize the class from json value, written in MainClass (return: TouchTool)
                        __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: TouchTool)

                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                        check_point_conformity: method used for check if a value is a point of the screen: (x, y) (return: bool)
                        check_duration_conformity: method used for check if a value is a duration in seconds: a positive number or 0 (return: bool)
                        check_touch_size_conformity: method used for check if an element is big enough for a finger (see MINIMUM_TOUCH_SIZE) (return: bool)

                    get methods:
                        get_distance: method used for get the distance between two points, in pixels (return: float (-1.0 if a point is not conform))
                        get_direction: method used for get the main direction of a movement (return: str (left, right, up or down, "" if the finger did not move or if a point is not conform))
                        get_gesture: method used for recognize a gesture, when the finger leaves the screen (return: str ("" if a value is not conform))

                    is methods:
                        is_movement: method used for know if the finger really moved: a finger always trembles a little (return: bool)
                        is_swipe: method used for know if a movement is quick and long enough for be a swipe (example: change of page) (return: bool)
                        is_point_in_area: method used for know if a point is in an area: (left, top, width, height) (return: bool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "touchTool", toolName: str = "TouchTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "TouchTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "TouchTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Tool.__init__(self,
                          toolId=toolId,
                          toolType=toolType,
                          toolName=toolName,
                          toolVersion=toolVersion,
                          toolConfig=toolConfig,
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

    ###static methods###
    """init methods"""
    """check methods"""
    @staticmethod
    def check_point_conformity(point: tuple):
        """
            method used for check if a value is a point of the screen: (x, y)

                return:
                    bool
        """
        pointIsConform = False

        if TouchTool.check_attribute_type_conformity(point, (tuple, list)) and len(point) == 2:
            if all(TouchTool.check_attribute_type_conformity(value, (int, float)) and TouchTool.check_attribute_type_conformity(value, bool) == False for value in point):
                # nan ("not a number") is never between two numbers: it is refused too
                pointIsConform = all(-MAX_GRAPHIC_SIZE <= value <= MAX_GRAPHIC_SIZE for value in point)

        return pointIsConform

    @staticmethod
    def check_duration_conformity(duration):
        """
            method used for check if a value is a duration in seconds: a positive number or 0

                return:
                    bool
        """
        durationIsConform = False

        if TouchTool.check_attribute_type_conformity(duration, (int, float)) and TouchTool.check_attribute_type_conformity(duration, bool) == False:
            if duration >= 0:
                durationIsConform = True

        return durationIsConform

    @staticmethod
    def check_touch_size_conformity(width, height):
        """
            method used for check if an element is big enough for a finger (see MINIMUM_TOUCH_SIZE)

                return:
                    bool
        """
        touchSizeIsConform = False

        if TouchTool.check_point_conformity((width, height)):
            if width >= MINIMUM_TOUCH_SIZE and height >= MINIMUM_TOUCH_SIZE:
                touchSizeIsConform = True

        return touchSizeIsConform

    """get methods"""
    @staticmethod
    def get_distance(startPoint: tuple, endPoint: tuple):
        """
            method used for get the distance between two points, in pixels

                return:
                    float (-1.0 if a point is not conform)
        """
        distance = -1.0

        if TouchTool.check_point_conformity(startPoint) and TouchTool.check_point_conformity(endPoint):
            distance = math.dist(startPoint, endPoint)

        return distance

    @staticmethod
    def get_direction(startPoint: tuple, endPoint: tuple):
        """
            method used for get the main direction of a movement

                return:
                    str (left, right, up or down, "" if the finger did not move or if a point is not conform)
        """
        direction = ""

        if TouchTool.is_movement(startPoint, endPoint):
            horizontalMovement = endPoint[0] - startPoint[0]
            verticalMovement = endPoint[1] - startPoint[1]

            if abs(horizontalMovement) >= abs(verticalMovement):
                direction = "right" if horizontalMovement > 0 else "left"
            else:
                direction = "down" if verticalMovement > 0 else "up"

        return direction

    @staticmethod
    def get_gesture(startPoint: tuple, endPoint: tuple, duration):
        """
            method used for recognize a gesture, when the finger leaves the screen
            (duration: time between the start and the end of the touch, in seconds)

                return:
                    str ("" if a value is not conform)
        """
        gesture = ""

        if TouchTool.get_distance(startPoint, endPoint) >= 0 and TouchTool.check_duration_conformity(duration):
            if TouchTool.is_swipe(startPoint, endPoint, duration):
                gesture = TOUCH_SWIPES[TouchTool.get_direction(startPoint, endPoint)]
            elif TouchTool.is_movement(startPoint, endPoint):
                gesture = TOUCH_DRAG
            elif duration >= TOUCH_LONG_PRESS_DURATION:
                gesture = TOUCH_LONG_PRESS
            else:
                gesture = TOUCH_TAP

        return gesture

    """is methods"""
    @staticmethod
    def is_movement(startPoint: tuple, endPoint: tuple):
        """
            method used for know if the finger really moved: a finger always trembles a little

                return:
                    bool
        """
        return TouchTool.get_distance(startPoint, endPoint) > TOUCH_MOVEMENT_DISTANCE

    @staticmethod
    def is_swipe(startPoint: tuple, endPoint: tuple, duration):
        """
            method used for know if a movement is quick and long enough for be a swipe (example: change of page)

                return:
                    bool
        """
        movementIsSwipe = False

        if TouchTool.check_duration_conformity(duration) and duration <= TOUCH_SWIPE_DURATION:
            movementIsSwipe = TouchTool.get_distance(startPoint, endPoint) >= TOUCH_SWIPE_DISTANCE

        return movementIsSwipe

    @staticmethod
    def is_point_in_area(point: tuple, area: tuple):
        """
            method used for know if a point is in an area: (left, top, width, height)

                return:
                    bool
        """
        pointIsInArea = False

        if TouchTool.check_point_conformity(point) and TouchTool.check_attribute_type_conformity(area, (tuple, list)) and len(area) == 4:
            if TouchTool.check_point_conformity(area[:2]) and TouchTool.check_point_conformity(area[2:]):
                left, top, width, height = area
                pointIsInArea = left <= point[0] < left + width and top <= point[1] < top + height

        return pointIsInArea
