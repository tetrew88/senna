"""extra import"""
import re
from datetime import datetime
from datetime import timedelta

"""core imports"""
from globalValues import SCENARIO_WEEK_DAYS
from classes.scenarios.scenarioConditions.scenarioCondition import *
from classes.tools.timeTools.timeTool import TimeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of time scenario condition"
BASIC_CLASS_DESCRIPTION = "class which describes a condition of a scenario on the hour and on the day"

class TimeScenarioCondition(ScenarioCondition):
    """
        class which describes a condition of a scenario on the hour and on the day: only at night, only the weekend...

            the hours are in the local time of the computer, like the ones that the user reads on the clock
            the start is accepted, the end is refused. The same hour two times: all the day
            a night which ends the next day belongs to the day of its start: friday 22:00 -> 6:00 is still good on saturday at 3:00

            example, the nights of the weekend:
                condition = TimeScenarioCondition(timeScenarioConditionStartHour="22:00", timeScenarioConditionEndHour="06:00", timeScenarioConditionDays=[4, 5], readOnly=False)

            heritage:
                MainClass
                ScenarioCondition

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

                scenarioConditionName: str

                timeScenarioConditionStartHour: str
                timeScenarioConditionEndHour: str
                timeScenarioConditionDays: list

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

                scenario condition informations:
                    scenarioConditionName: name of the condition, chosen by the user, "" if it is unknown (str)

                time informations:
                    timeScenarioConditionStartHour: first accepted hour, in local time (str, example: "22:00")
                    timeScenarioConditionEndHour: hour from which the condition is refused, in local time (str, example: "06:00")
                    timeScenarioConditionDays: accepted days (list(int), 0: monday, 6: sunday, []: never)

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
                    check_hour_conformity: method used for check if a value can be an hour (return: bool)
                    check_days_conformity: method used for check if a value can be the accepted days (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: TimeScenarioCondition)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: TimeScenarioCondition)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: TimeScenarioCondition)

                check methods:
                    check_timeScenarioConditionStartHour_conformity: method used for check the conformity of the timeScenarioConditionStartHour attribute (return: bool)
                    check_timeScenarioConditionEndHour_conformity: method used for check the conformity of the timeScenarioConditionEndHour attribute (return: bool)
                    check_timeScenarioConditionDays_conformity: method used for check the conformity of the timeScenarioConditionDays attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                condition methods:
                    is_fulfilled: method used for know if the current hour is accepted (return: bool)
                    is_datetime_accepted: method used for know if a datetime is accepted (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, timeScenarioConditionStartHour: str = "00:00", timeScenarioConditionEndHour: str = "00:00", timeScenarioConditionDays: list = None, scenarioConditionName: str = "", id: int = 0, readOnly: bool = True, classType: str = "TimeScenarioCondition", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "TimeScenarioCondition", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ScenarioCondition.__init__(self,
                                       scenarioConditionName=scenarioConditionName,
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

            if timeScenarioConditionDays is None:
                timeScenarioConditionDays = SCENARIO_WEEK_DAYS

            if self.check_hour_conformity(timeScenarioConditionStartHour):
                if self.check_hour_conformity(timeScenarioConditionEndHour):
                    if self.check_days_conformity(timeScenarioConditionDays):
                        self._timeScenarioConditionStartHour = timeScenarioConditionStartHour
                        self._timeScenarioConditionEndHour = timeScenarioConditionEndHour
                        self._timeScenarioConditionDays = timeScenarioConditionDays.copy()
                    else:
                        raise TypeError("timeScenarioConditionDays must be a list of different days, 0 (monday) to 6 (sunday)")
                else:
                    raise TypeError("timeScenarioConditionEndHour must be an hour between 00:00 and 23:59")
            else:
                raise TypeError("timeScenarioConditionStartHour must be an hour between 00:00 and 23:59")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_hour_conformity(hour):
        """
            method used for check if a value can be an hour: "00:00" to "23:59", always with two digits

                return:
                    bool
        """
        hourIsConform = False

        # fullmatch: all the text must be an hour. [0-9] and not \d: \d accepts the digits of the other alphabets
        if MainClass.check_attribute_type_conformity(hour, str) and re.fullmatch("([01][0-9]|2[0-3]):[0-5][0-9]", hour) is not None:
            hourIsConform = True

        return hourIsConform

    @staticmethod
    def check_days_conformity(days):
        """
            method used for check if a value can be the accepted days: a list of different numbers, 0 (monday) to 6 (sunday)

                return:
                    bool
        """
        daysAreConform = False

        if MainClass.check_attribute_type_conformity(days, list):
            daysAreConform = True
            knownDays = []

            for day in days:
                # python accepts True as the number 1: it is refused here
                if MainClass.check_attribute_type_conformity(day, int) == False or MainClass.check_attribute_type_conformity(day, bool) or day not in SCENARIO_WEEK_DAYS or day in knownDays:
                    daysAreConform = False
                    break

                knownDays.append(day)

        return daysAreConform

    ###Properties###
    @property
    def timeScenarioConditionStartHour(self):
        return self._timeScenarioConditionStartHour

    @timeScenarioConditionStartHour.setter
    def timeScenarioConditionStartHour(self, value):
        if self.readOnly == False:
            if self.check_hour_conformity(value):
                self._timeScenarioConditionStartHour = value
                self.update_update_informations()
            else:
                raise TypeError("timeScenarioConditionStartHour must be an hour between 00:00 and 23:59")
        else:
            raise PermissionError("readOnly class")

    @property
    def timeScenarioConditionEndHour(self):
        return self._timeScenarioConditionEndHour

    @timeScenarioConditionEndHour.setter
    def timeScenarioConditionEndHour(self, value):
        if self.readOnly == False:
            if self.check_hour_conformity(value):
                self._timeScenarioConditionEndHour = value
                self.update_update_informations()
            else:
                raise TypeError("timeScenarioConditionEndHour must be an hour between 00:00 and 23:59")
        else:
            raise PermissionError("readOnly class")

    @property
    def timeScenarioConditionDays(self):
        # copy: the list of the class only changes with the setter
        return self._timeScenarioConditionDays.copy()

    @timeScenarioConditionDays.setter
    def timeScenarioConditionDays(self, value):
        if self.readOnly == False:
            if self.check_days_conformity(value):
                self._timeScenarioConditionDays = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("timeScenarioConditionDays must be a list of different days, 0 (monday) to 6 (sunday)")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_timeScenarioConditionStartHour_conformity(self):
        """
            method used for check the timeScenarioConditionStartHour attribute conformity

                return:
                    bool
        """
        timeScenarioConditionStartHourIsConform = False

        if self.check_hour_conformity(self.timeScenarioConditionStartHour):
            timeScenarioConditionStartHourIsConform = True

        return timeScenarioConditionStartHourIsConform

    def check_timeScenarioConditionEndHour_conformity(self):
        """
            method used for check the timeScenarioConditionEndHour attribute conformity

                return:
                    bool
        """
        timeScenarioConditionEndHourIsConform = False

        if self.check_hour_conformity(self.timeScenarioConditionEndHour):
            timeScenarioConditionEndHourIsConform = True

        return timeScenarioConditionEndHourIsConform

    def check_timeScenarioConditionDays_conformity(self):
        """
            method used for check the timeScenarioConditionDays attribute conformity

                return:
                    bool
        """
        timeScenarioConditionDaysIsConform = False

        if self.check_days_conformity(self._timeScenarioConditionDays):
            timeScenarioConditionDaysIsConform = True

        return timeScenarioConditionDaysIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ScenarioCondition.check_attributes_conformity(self):
            if (self.check_timeScenarioConditionStartHour_conformity()
                    and self.check_timeScenarioConditionEndHour_conformity()
                    and self.check_timeScenarioConditionDays_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """condition methods"""
    def is_fulfilled(self, scenario, programManagers):
        """
            method used for know if the current hour is accepted

                return:
                    bool
        """
        return self.is_datetime_accepted(TimeTool.get_current_datetime())

    def is_datetime_accepted(self, localDatetime: datetime):
        """
            method used for know if a datetime, in the local time of the computer, is accepted: its day and its hour

                return:
                    bool
        """
        datetimeIsAccepted = False
        # two texts "HH:MM" are in the same order as their hours
        hour = localDatetime.strftime("%H:%M")
        today = localDatetime.weekday()
        yesterday = (localDatetime - timedelta(days=1)).weekday()
        startHour = self.timeScenarioConditionStartHour
        endHour = self.timeScenarioConditionEndHour

        if startHour == endHour:
            datetimeIsAccepted = today in self.timeScenarioConditionDays

        elif startHour < endHour:
            datetimeIsAccepted = today in self.timeScenarioConditionDays and startHour <= hour < endHour

        # the end is the next day
        elif hour >= startHour:
            datetimeIsAccepted = today in self.timeScenarioConditionDays

        elif hour < endHour:
            datetimeIsAccepted = yesterday in self.timeScenarioConditionDays

        return datetimeIsAccepted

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
                for key in updateData.keys():
                    if key == "timeScenarioConditionStartHour":
                        self.timeScenarioConditionStartHour = updateData[key]
                        success = True

                    elif key == "timeScenarioConditionEndHour":
                        self.timeScenarioConditionEndHour = updateData[key]
                        success = True

                    elif key == "timeScenarioConditionDays":
                        self.timeScenarioConditionDays = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ScenarioCondition.update(self, updateData):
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
            superData = ScenarioCondition.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'timeScenarioConditionStartHour': self.timeScenarioConditionStartHour,
                    'timeScenarioConditionEndHour': self.timeScenarioConditionEndHour,
                    'timeScenarioConditionDays': self.timeScenarioConditionDays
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
                    self.timeScenarioConditionStartHour = data['timeScenarioConditionStartHour']
                    self.timeScenarioConditionEndHour = data['timeScenarioConditionEndHour']
                    self.timeScenarioConditionDays = data['timeScenarioConditionDays']

                    if ScenarioCondition.from_dict(self, data):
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
            return (f"{ScenarioCondition.__str__(self)}\
                timeScenarioConditionStartHour: {self.timeScenarioConditionStartHour}\n\
                timeScenarioConditionEndHour: {self.timeScenarioConditionEndHour}\n\
                timeScenarioConditionDays: {self.timeScenarioConditionDays}\n")
        else:
            return NOT_CONFORM_TEXT