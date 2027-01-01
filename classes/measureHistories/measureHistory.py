"""extra import"""
import copy
import math

"""core imports"""
from globalValues import MAX_MEASURE_HISTORY_TEXT_LENGTH
from globalValues import MEASURE_HISTORY_HOLE_LIMIT
from globalValues import MEASURE_HISTORY_POINT_DURATION
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of measure history"
BASIC_CLASS_DESCRIPTION = "class which describes the past of a measure: the temperatures of a sensor or of a room, the power of a plug..."

class MeasureHistory(MainClass):
    """
        class which describes the past of a measure: the temperatures of a sensor or of a room, the power of a plug...

            it is the answer of MeasureHistoryManager, for read or draw a period: changing it does not change what is saved

            a point gathers the measures of a few minutes or of a few hours: {"time", "value", "minimum", "maximum"}
                time: beginning of the point, number of seconds since 1970 in UTC (int)
                value: average of the measures of the point (int or float), minimum and maximum: smallest and biggest ones

            example:
                history = manager.get_history(sensor.uuid, MEASURE_SENSOR_TEMPERATURE)
                history.get_minimum(), history.get_average(), history.get_maximum(), history.measureHistoryUnit -> 18.5, 20.1, 21.5, "°C"

            heritage:
                MainClass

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

                measureHistoryType: str
                measureHistoryUnit: str
                measureHistorySourceId: str
                measureHistorySourceName: str
                measureHistoryPlaceId: str
                measureHistoryPointDuration: int
                measureHistoryPoints: list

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

                measure history informations:
                    measureHistoryType: what is measured: "temperature", "humidity"... (str)
                    measureHistoryUnit: unit of the measures: "°C", "%"... (str)
                    measureHistorySourceId: what measures: the uuid of a device, or the name given by a program ("": several sources, for a place) (str)
                    measureHistorySourceName: name of the source, shown to the user (str)
                    measureHistoryPlaceId: place where the source was: placeId of a room or of an exterior ("": no place) (str)
                    measureHistoryPointDuration: duration of each point, in seconds (int)
                    measureHistoryPoints: points, the oldest first (list)
                    measureHistoryPointsCount: number of points (int) (readonly)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes but it is the same on all the computers (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_text_conformity: method used for check if a value can be a type, a unit, a name or an id: 100 visible characters maximum, "" is accepted (return: bool)
                    check_measure_conformity: method used for check if a value is a measure: a number, infinite and "not a number" are refused, like True and False (return: bool)
                    check_point_duration_conformity: method used for check if a value can be the duration of a point: a number of seconds, 1 or more (return: bool)
                    check_points_conformity: method used for check if a value can be the points of a history: the oldest first, and never two points at the same time (return: bool)
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event: the measures say when someone is at home (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: MeasureHistory)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: MeasureHistory)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: MeasureHistory)

                check methods:
                    check_measureHistoryType_conformity: method used for check the measureHistoryType attribute conformity (return: bool)
                    check_measureHistoryUnit_conformity: method used for check the measureHistoryUnit attribute conformity (return: bool)
                    check_measureHistorySourceId_conformity: method used for check the measureHistorySourceId attribute conformity (return: bool)
                    check_measureHistorySourceName_conformity: method used for check the measureHistorySourceName attribute conformity (return: bool)
                    check_measureHistoryPlaceId_conformity: method used for check the measureHistoryPlaceId attribute conformity (return: bool)
                    check_measureHistoryPointDuration_conformity: method used for check the measureHistoryPointDuration attribute conformity (return: bool)
                    check_measureHistoryPoints_conformity: method used for check the measureHistoryPoints attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                calculation methods:
                    get_minimum: method used for get the smallest measure of the period (return: int or float (None if there is no point))
                    get_maximum: method used for get the biggest measure of the period (return: int or float (None if there is no point))
                    get_average: method used for get the average of the period, each point counts the same (return: float (None if there is no point))
                    get_last_point: method used for get the newest point (return: dict (None if there is no point))
                    get_sections: method used for get the points without holes: a new section begins when the source did not measure for too long (return: list(list(dict)) ([] if there is no point))
                    cut_points: method used by get_sections and by the curves for cut a list of points at each hole, see MEASURE_HISTORY_HOLE_LIMIT in globalValues (return: list(list(dict)) ([] if there is no point))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, measureHistoryType: str = "", measureHistoryUnit: str = "", measureHistorySourceId: str = "", measureHistorySourceName: str = "", measureHistoryPlaceId: str = "", measureHistoryPointDuration: int = MEASURE_HISTORY_POINT_DURATION, measureHistoryPoints: list = None, id: int = 0, readOnly: bool = True, classType: str = "MeasureHistory", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MeasureHistory", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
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

            # None: a list written in the parameters would be shared by all the instances
            if measureHistoryPoints is None:
                measureHistoryPoints = []

            if self.check_text_conformity(measureHistoryType):
                if self.check_text_conformity(measureHistoryUnit):
                    if self.check_text_conformity(measureHistorySourceId):
                        if self.check_text_conformity(measureHistorySourceName):
                            if self.check_text_conformity(measureHistoryPlaceId):
                                if self.check_point_duration_conformity(measureHistoryPointDuration):
                                    if self.check_points_conformity(measureHistoryPoints):
                                        self._measureHistoryType = measureHistoryType
                                        self._measureHistoryUnit = measureHistoryUnit
                                        self._measureHistorySourceId = measureHistorySourceId
                                        self._measureHistorySourceName = measureHistorySourceName
                                        self._measureHistoryPlaceId = measureHistoryPlaceId
                                        self._measureHistoryPointDuration = measureHistoryPointDuration
                                        self._measureHistoryPoints = measureHistoryPoints.copy()
                                    else:
                                        raise TypeError('measureHistoryPoints must be a list of {"time", "value", "minimum", "maximum"}, the oldest first')
                                else:
                                    raise TypeError("measureHistoryPointDuration must be an int bigger than 0")
                            else:
                                raise TypeError("measureHistoryPlaceId must be a short text without invisible character")
                        else:
                            raise TypeError("measureHistorySourceName must be a short text without invisible character")
                    else:
                        raise TypeError("measureHistorySourceId must be a short text without invisible character")
                else:
                    raise TypeError("measureHistoryUnit must be a short text without invisible character")
            else:
                raise TypeError("measureHistoryType must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_text_conformity(text):
        """
            method used for check if a value can be a type, a unit, a name or an id: 100 visible characters maximum, "" is accepted
            (these texts are written in the logs: a line break would allow to write a false line)

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(text, str) and len(text) <= MAX_MEASURE_HISTORY_TEXT_LENGTH and text.isprintable()

    @staticmethod
    def check_measure_conformity(measure):
        """
            method used for check if a value is a measure: a number, infinite and "not a number" are refused, like True and False

                return:
                    bool
        """
        measureIsConform = False

        if MainClass.check_attribute_type_conformity(measure, (int, float)) and MainClass.check_attribute_type_conformity(measure, bool) == False:
            measureIsConform = math.isfinite(measure)

        return measureIsConform

    @staticmethod
    def check_point_duration_conformity(duration):
        """
            method used for check if a value can be the duration of a point: a number of seconds, 1 or more

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(duration, int) and MainClass.check_attribute_type_conformity(duration, bool) == False and duration > 0

    @staticmethod
    def check_points_conformity(points):
        """
            method used for check if a value can be the points of a history: the oldest first, and never two points at the same time

                return:
                    bool
        """
        pointsAreConform = MainClass.check_attribute_type_conformity(points, list)
        lastTime = None

        if pointsAreConform:
            for point in points:
                if MainClass.check_attribute_type_conformity(point, dict) == False or all(MeasureHistory.check_measure_conformity(point.get(name)) for name in ["time", "value", "minimum", "maximum"]) == False:
                    pointsAreConform = False
                elif lastTime is not None and point["time"] <= lastTime:
                    pointsAreConform = False

                if pointsAreConform == False:
                    break

                lastTime = point["time"]

        return pointsAreConform

    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event: the measures say when someone is at home
            (written again by a daughter or a mod which has another private information)

                return:
                    list(str)
        """
        return ["measureHistoryPoints"]

    ###Properties###
    @property
    def measureHistoryType(self):
        return self._measureHistoryType

    @measureHistoryType.setter
    def measureHistoryType(self, value):
        if self.readOnly == False:
            if self.check_text_conformity(value):
                self._measureHistoryType = value
                self.update_update_informations()
            else:
                raise TypeError("measureHistoryType must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def measureHistoryUnit(self):
        return self._measureHistoryUnit

    @measureHistoryUnit.setter
    def measureHistoryUnit(self, value):
        if self.readOnly == False:
            if self.check_text_conformity(value):
                self._measureHistoryUnit = value
                self.update_update_informations()
            else:
                raise TypeError("measureHistoryUnit must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def measureHistorySourceId(self):
        return self._measureHistorySourceId

    @measureHistorySourceId.setter
    def measureHistorySourceId(self, value):
        if self.readOnly == False:
            if self.check_text_conformity(value):
                self._measureHistorySourceId = value
                self.update_update_informations()
            else:
                raise TypeError("measureHistorySourceId must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def measureHistorySourceName(self):
        return self._measureHistorySourceName

    @measureHistorySourceName.setter
    def measureHistorySourceName(self, value):
        if self.readOnly == False:
            if self.check_text_conformity(value):
                self._measureHistorySourceName = value
                self.update_update_informations()
            else:
                raise TypeError("measureHistorySourceName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def measureHistoryPlaceId(self):
        return self._measureHistoryPlaceId

    @measureHistoryPlaceId.setter
    def measureHistoryPlaceId(self, value):
        if self.readOnly == False:
            if self.check_text_conformity(value):
                self._measureHistoryPlaceId = value
                self.update_update_informations()
            else:
                raise TypeError("measureHistoryPlaceId must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def measureHistoryPointDuration(self):
        return self._measureHistoryPointDuration

    @measureHistoryPointDuration.setter
    def measureHistoryPointDuration(self, value):
        if self.readOnly == False:
            if self.check_point_duration_conformity(value):
                self._measureHistoryPointDuration = value
                self.update_update_informations()
            else:
                raise TypeError("measureHistoryPointDuration must be an int bigger than 0")
        else:
            raise PermissionError("readOnly class")

    @property
    def measureHistoryPoints(self):
        # copy: only the setter changes the list
        return self._measureHistoryPoints.copy()

    @measureHistoryPoints.setter
    def measureHistoryPoints(self, value):
        if self.readOnly == False:
            if self.check_points_conformity(value):
                self._measureHistoryPoints = value.copy()
                self.update_update_informations()
            else:
                raise TypeError('measureHistoryPoints must be a list of {"time", "value", "minimum", "maximum"}, the oldest first')
        else:
            raise PermissionError("readOnly class")

    @property
    def measureHistoryPointsCount(self):
        return len(self._measureHistoryPoints)

    @measureHistoryPointsCount.setter
    def measureHistoryPointsCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_measureHistoryType_conformity(self):
        """
            method used for check the measureHistoryType attribute conformity

                return:
                    bool
        """
        measureHistoryTypeIsConform = False

        if self.check_text_conformity(self.measureHistoryType):
            measureHistoryTypeIsConform = True

        return measureHistoryTypeIsConform

    def check_measureHistoryUnit_conformity(self):
        """
            method used for check the measureHistoryUnit attribute conformity

                return:
                    bool
        """
        measureHistoryUnitIsConform = False

        if self.check_text_conformity(self.measureHistoryUnit):
            measureHistoryUnitIsConform = True

        return measureHistoryUnitIsConform

    def check_measureHistorySourceId_conformity(self):
        """
            method used for check the measureHistorySourceId attribute conformity

                return:
                    bool
        """
        measureHistorySourceIdIsConform = False

        if self.check_text_conformity(self.measureHistorySourceId):
            measureHistorySourceIdIsConform = True

        return measureHistorySourceIdIsConform

    def check_measureHistorySourceName_conformity(self):
        """
            method used for check the measureHistorySourceName attribute conformity

                return:
                    bool
        """
        measureHistorySourceNameIsConform = False

        if self.check_text_conformity(self.measureHistorySourceName):
            measureHistorySourceNameIsConform = True

        return measureHistorySourceNameIsConform

    def check_measureHistoryPlaceId_conformity(self):
        """
            method used for check the measureHistoryPlaceId attribute conformity

                return:
                    bool
        """
        measureHistoryPlaceIdIsConform = False

        if self.check_text_conformity(self.measureHistoryPlaceId):
            measureHistoryPlaceIdIsConform = True

        return measureHistoryPlaceIdIsConform

    def check_measureHistoryPointDuration_conformity(self):
        """
            method used for check the measureHistoryPointDuration attribute conformity

                return:
                    bool
        """
        measureHistoryPointDurationIsConform = False

        if self.check_point_duration_conformity(self.measureHistoryPointDuration):
            measureHistoryPointDurationIsConform = True

        return measureHistoryPointDurationIsConform

    def check_measureHistoryPoints_conformity(self):
        """
            method used for check the measureHistoryPoints attribute conformity

                return:
                    bool
        """
        measureHistoryPointsIsConform = False

        if self.check_points_conformity(self._measureHistoryPoints):
            measureHistoryPointsIsConform = True

        return measureHistoryPointsIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_measureHistoryType_conformity()
                    and self.check_measureHistoryUnit_conformity()
                    and self.check_measureHistorySourceId_conformity()
                    and self.check_measureHistorySourceName_conformity()
                    and self.check_measureHistoryPlaceId_conformity()
                    and self.check_measureHistoryPointDuration_conformity()
                    and self.check_measureHistoryPoints_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """calculation methods"""
    def get_minimum(self):
        """
            method used for get the smallest measure of the period

                return:
                    int or float (None if there is no point)
        """
        return min([point["minimum"] for point in self._measureHistoryPoints], default=None)

    def get_maximum(self):
        """
            method used for get the biggest measure of the period

                return:
                    int or float (None if there is no point)
        """
        return max([point["maximum"] for point in self._measureHistoryPoints], default=None)

    def get_average(self):
        """
            method used for get the average of the period, each point counts the same

                return:
                    float (None if there is no point)
        """
        average = None

        if self._measureHistoryPoints != []:
            average = sum(point["value"] for point in self._measureHistoryPoints) / len(self._measureHistoryPoints)

        return average

    def get_last_point(self):
        """
            method used for get the newest point

                return:
                    dict (None if there is no point)
        """
        lastPoint = None

        if self._measureHistoryPoints != []:
            lastPoint = copy.copy(self._measureHistoryPoints[-1])

        return lastPoint

    def get_sections(self):
        """
            method used for get the points without holes: a new section begins when the source did not measure for too long
            (example: a sensor without battery during two days, its curve must not go through these days)

                return:
                    list(list(dict)) ([] if there is no point)
        """
        return MeasureHistory.cut_points(self._measureHistoryPoints, self.measureHistoryPointDuration)

    @staticmethod
    def cut_points(points: list, pointDuration: int):
        """
            method used by get_sections and by the curves for cut a list of points at each hole, see MEASURE_HISTORY_HOLE_LIMIT in globalValues

                return:
                    list(list(dict)) ([] if there is no point)
        """
        sections = []

        for point in points:
            if sections != [] and point["time"] - sections[-1][-1]["time"] <= pointDuration * MEASURE_HISTORY_HOLE_LIMIT:
                sections[-1].append(point)
            else:
                sections.append([point])

        return sections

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
                for key in ["measureHistoryType", "measureHistoryUnit", "measureHistorySourceId", "measureHistorySourceName", "measureHistoryPlaceId", "measureHistoryPointDuration", "measureHistoryPoints"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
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
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'measureHistoryType': self.measureHistoryType,
                    'measureHistoryUnit': self.measureHistoryUnit,
                    'measureHistorySourceId': self.measureHistorySourceId,
                    'measureHistorySourceName': self.measureHistorySourceName,
                    'measureHistoryPlaceId': self.measureHistoryPlaceId,
                    'measureHistoryPointDuration': self.measureHistoryPointDuration,
                    'measureHistoryPoints': self.measureHistoryPoints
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
                    self.measureHistoryType = data['measureHistoryType']
                    self.measureHistoryUnit = data['measureHistoryUnit']
                    self.measureHistorySourceId = data['measureHistorySourceId']
                    self.measureHistorySourceName = data['measureHistorySourceName']
                    self.measureHistoryPlaceId = data['measureHistoryPlaceId']
                    self.measureHistoryPointDuration = data['measureHistoryPointDuration']
                    self.measureHistoryPoints = data['measureHistoryPoints']

                    if MainClass.from_dict(self, data):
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
            return (f"{MainClass.__str__(self)}\
                measureHistoryType: {self.measureHistoryType}\n\
                measureHistoryUnit: {self.measureHistoryUnit}\n\
                measureHistorySourceId: {self.measureHistorySourceId}\n\
                measureHistorySourceName: {self.measureHistorySourceName}\n\
                measureHistoryPlaceId: {self.measureHistoryPlaceId}\n\
                measureHistoryPointDuration: {self.measureHistoryPointDuration}\n\
                measureHistoryPoints: {self.measureHistoryPointsCount}\n")
        else:
            return NOT_CONFORM_TEXT
