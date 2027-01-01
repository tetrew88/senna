"""extra import"""
import json
import uuid
from datetime import datetime
from datetime import timezone

"""core imports"""
from globalValues import MAX_MEASURE_HISTORY_TEXT_LENGTH
from globalValues import MEASURE_HISTORY_DECIMALS
from globalValues import MEASURE_HISTORY_KEPT_DURATION
from globalValues import MEASURE_HISTORY_LONG_POINT_DURATION
from globalValues import MEASURE_HISTORY_MAX_SHOWN_POINTS
from globalValues import MEASURE_HISTORY_POINT_DURATION
from globalValues import MEASURE_HISTORY_SHOWN_DURATIONS
from classes.measureHistories.measureHistory import MeasureHistory
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of measure history tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a measure history tool"

class MeasureHistoryTool(Tool):
    """
        class contained all basic information/functinality of a measure history tool

            it does the calculations of the history of the measures, it reads and writes nothing:
            - the numbers of a point are kept in a list: [total of the measures, number of measures, smallest one, biggest one]
            - so two points can be gathered without losing anything: 12 points of 5 minutes give the real average of their hour

            example:
            numbers = MeasureHistoryTool.add_measure(None, 20)          # [20, 1, 20, 20]
            numbers = MeasureHistoryTool.add_measure(numbers, 22)       # [42, 2, 20, 22]
            MeasureHistoryTool.build_points({600: numbers})             # [{"time": 600, "value": 21, "minimum": 20, "maximum": 22}]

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
                    toolType: category/type of the tool (str)
                    toolName: name of the tool (str)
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

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    get_clean_text: method used for get a text accepted by MeasureHistory: the name of a device can be too long or contain an invisible character (return: str ("" if the value is not a text))
                    get_history_uuid: method used for get the identifier of a history: always the same one for the same values, in all the programs (return: str)
                    get_timestamp: method used for get the number of seconds since 1970 in UTC (return: int (None if the value is not a usable datetime))
                    get_point_time: method used for get the beginning of the point which contains a moment (return: int)
                    choose_point_duration: method used for choose the duration of the points for show a period: enough points for a beautiful curve, never too many for a small computer (return: int (in seconds))
                    add_measure: method used for add a measure to the numbers of a point (return: list ([total, number of measures, smallest one, biggest one]))
                    gather_numbers: method used for gather the numbers of two points (return: list ([total, number of measures, smallest one, biggest one]))
                    gather_points: method used for add points to others, each one goes in the point which contains its beginning (return: dict (points))
                    combine_sources: method used for get only one list of points from the ones of several sources: all the sensors of a room (return: dict ({time: numbers}))
                    build_points: method used for get the points given to MeasureHistory (return: list(dict) ([{"time": int, "value": int or float, "minimum": int or float, "maximum": int or float}], the oldest first))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: MeasureHistoryTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: MeasureHistoryTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: MeasureHistoryTool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "measureHistoryTool", toolName: str = "MeasureHistoryTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "MeasureHistoryTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MeasureHistoryTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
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
    """text methods"""
    @staticmethod
    def get_clean_text(text: str):
        """
            method used for get a text accepted by MeasureHistory: the name of a device can be too long or contain an invisible character

                return:
                    str ("" if the value is not a text)
        """
        cleanText = ""

        if MeasureHistoryTool.check_attribute_type_conformity(text, str):
            cleanText = "".join(character for character in text if character.isprintable())[:MAX_MEASURE_HISTORY_TEXT_LENGTH]

        return cleanText

    @staticmethod
    def get_history_uuid(measureType: str, unit: str, sourceId: str, placeId: str):
        """
            method used for get the identifier of a history: always the same one for the same values, in all the programs
            (a sensor moved to another room begins another history: the past of a room is never mixed with the past of another one)

                return:
                    str
        """
        return str(uuid.uuid5(uuid.NAMESPACE_OID, json.dumps([measureType, unit, sourceId, placeId])))

    """time methods"""
    @staticmethod
    def get_timestamp(value: datetime = None):
        """
            method used for get the number of seconds since 1970 in UTC
            (None: now. A datetime without timezone is in the local time of the computer)

                return:
                    int (None if the value is not a usable datetime)
        """
        timestamp = None

        if value is None:
            value = datetime.now(timezone.utc)

        if MeasureHistoryTool.check_attribute_type_conformity(value, datetime):
            utcDatetime = MeasureHistoryTool.get_utc_datetime(value)

            if utcDatetime is not None:
                timestamp = int(utcDatetime.timestamp())

        return timestamp

    @staticmethod
    def get_point_time(timestamp: int, pointDuration: int):
        """
            method used for get the beginning of the point which contains a moment

                example:
                    1000, 300 -> 900

                return:
                    int
        """
        return int(timestamp // pointDuration * pointDuration)

    @staticmethod
    def choose_point_duration(startTime: int, endTime: int, currentTime: int = None):
        """
            method used for choose the duration of the points for show a period: enough points for a beautiful curve, never too many for a small computer
            (the points of 5 minutes are only kept one month: an older period is shown with the ones of one hour. currentTime: None for now)

                return:
                    int (in seconds)
        """
        if currentTime is None:
            currentTime = MeasureHistoryTool.get_timestamp()

        smallestDuration = MEASURE_HISTORY_POINT_DURATION

        if startTime < currentTime - MEASURE_HISTORY_KEPT_DURATION:
            smallestDuration = MEASURE_HISTORY_LONG_POINT_DURATION

        durations = [duration for duration in MEASURE_HISTORY_SHOWN_DURATIONS if duration >= smallestDuration]
        pointDuration = durations[0]

        for duration in durations:
            if (endTime - startTime) / pointDuration > MEASURE_HISTORY_MAX_SHOWN_POINTS:
                pointDuration = duration

        return pointDuration

    """points methods"""
    @staticmethod
    def add_measure(numbers: list, measure: float):
        """
            method used for add a measure to the numbers of a point
            (numbers: None for a new point)

                return:
                    list ([total, number of measures, smallest one, biggest one])
        """
        return MeasureHistoryTool.gather_numbers(numbers, [measure, 1, measure, measure])

    @staticmethod
    def gather_numbers(numbers: list, otherNumbers: list):
        """
            method used for gather the numbers of two points
            (numbers: None if there is only the other point)

                return:
                    list ([total, number of measures, smallest one, biggest one])
        """
        gatheredNumbers = list(otherNumbers)

        if numbers is not None:
            gatheredNumbers = [numbers[0] + otherNumbers[0], numbers[1] + otherNumbers[1], min(numbers[2], otherNumbers[2]), max(numbers[3], otherNumbers[3])]

        return gatheredNumbers

    @staticmethod
    def gather_points(points: dict, otherPoints: dict, pointDuration: int):
        """
            method used for add points to others, each one goes in the point which contains its beginning
            (points: {time: numbers}, changed by the method)

                return:
                    dict (points)
        """
        for time, numbers in otherPoints.items():
            pointTime = MeasureHistoryTool.get_point_time(time, pointDuration)
            points[pointTime] = MeasureHistoryTool.gather_numbers(points.get(pointTime), numbers)

        return points

    @staticmethod
    def combine_sources(sourcesPoints: list, isSummed: bool):
        """
            method used for get only one list of points from the ones of several sources: all the sensors of a room
                - sourcesPoints: list of {time: numbers}
                - isSummed: True for add them (two plugs of 100 W use 200 W), False for their average. A source which did not measure is ignored

                return:
                    dict ({time: numbers})
        """
        points = {}
        times = {time for sourcePoints in sourcesPoints for time in sourcePoints}

        for time in times:
            sourcesNumbers = [sourcePoints[time] for sourcePoints in sourcesPoints if time in sourcePoints]
            averages = [numbers[0] / numbers[1] for numbers in sourcesNumbers]

            # each source counts the same, even if one of them has measured more often
            if isSummed:
                points[time] = [sum(averages), 1, sum(numbers[2] for numbers in sourcesNumbers), sum(numbers[3] for numbers in sourcesNumbers)]
            else:
                points[time] = [sum(averages), len(averages), min(numbers[2] for numbers in sourcesNumbers), max(numbers[3] for numbers in sourcesNumbers)]

        return points

    @staticmethod
    def build_points(points: dict):
        """
            method used for get the points given to MeasureHistory

                return:
                    list(dict) ([{"time": int, "value": int or float, "minimum": int or float, "maximum": int or float}], the oldest first)
        """
        builtPoints = []

        for time in sorted(points):
            total, count, minimum, maximum = points[time]
            builtPoints.append({
                "time": time,
                "value": round(total / count, MEASURE_HISTORY_DECIMALS),
                "minimum": round(minimum, MEASURE_HISTORY_DECIMALS),
                "maximum": round(maximum, MEASURE_HISTORY_DECIMALS)
            })

        return builtPoints
