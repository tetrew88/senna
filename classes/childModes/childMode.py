"""extra import"""
import re

"""core imports"""
from globalValues import CHILD_MODE_NO_LIMIT
from globalValues import CHILD_MODE_REASON_HOURS
from globalValues import CHILD_MODE_REASON_TIME
from globalValues import CHILD_MODE_STATE_ENABLED
from globalValues import CHILD_MODE_STATES
from globalValues import CHILD_MODE_WEEKEND_DAYS
from globalValues import MAX_CHILD_MODE_ITEMS
from globalValues import MAX_CHILD_MODE_TIME
from classes.mainClass import *
from classes.tools.timeTools.timeTool import TimeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of child mode"
BASIC_CLASS_DESCRIPTION = "class which describes what an adult chose for a child: a simple home page, a daily time in front of the screen, hours"

class ChildMode(MainClass):
    """
        class which describes what an adult chose for a child: a simple home page, a daily time in front of the screen, hours:

            each limit can stay off: 0 for a daily time, "" for an hour, False for the simple home page
            it only calculates: ChildModeManager keeps it, and the interface locks the screen

            example:
                childMode = ChildMode(childModeUserName="lea", childModeDailyTime=60, childModeEndHour="20:00", readOnly=False)
                childMode.add_used_time(1800)
                childMode.get_remaining_time()          # 1800: half an hour
                childMode.get_refusal_reason()          # "": the screen is allowed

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
                childModeUserName: str
                childModeState: str
                childModeHomeIsSimple: bool
                childModeItems: list
                childModeDailyTime: int
                childModeWeekendTime: int
                childModeStartHour: str
                childModeEndHour: str
                childModeUsedDay: str
                childModeUsedTime: float
                childModeAllowedUntil: str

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

                child mode informations:
                    childModeUserName: name of the account of the child (str)
                    childModeState: state of the child mode, one of CHILD_MODE_STATES: enabled, disabled (str)
                    childModeHomeIsSimple: allow to know if the home page only shows childModeItems (bool)
                    childModeItems: things allowed on the simple home page, the interface chooses their names, example: application:Minuteur (list)
                    childModeDailyTime: daily time from monday to friday, in minutes, 0: no limit (int)
                    childModeWeekendTime: daily time of the weekend, in minutes, 0: no limit (int)
                    childModeStartHour: first hour allowed, in the local time, "": no limit (str)
                    childModeEndHour: hour of the end, in the local time, "": no limit (str)
                    childModeUsedDay: day of childModeUsedTime, in the local time, written like 2019-03-08 (str)
                    childModeUsedTime: time already used this day, in seconds (float)
                    childModeAllowedUntil: end of the time given by an adult in addition, in UTC, "" if nothing was given (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ChildMode)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ChildMode)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ChildMode)
                    check_items_conformity: method used for check if a value can be the list of the allowed things (return: bool)
                    check_time_conformity: method used for check if a value can be a daily time: a whole number of minutes, 24 hours maximum (return: bool)
                    check_hour_conformity: method used for check if a value can be an hour of the day, written like 07:30 (return: bool)
                    check_used_time_conformity: method used for check if a value can be a used time (return: bool)
                    get_hour_seconds: method used for get the number of seconds between midnight and an hour (return: int)
                    get_local_datetime: method used for get the date in the local time of the computer: the days and the hours are the ones of the clock on the wall (return: datetime)

                check methods:
                    check_childModeUserName_conformity: method used for check the childModeUserName attribute conformity (return: bool)
                    check_childModeState_conformity: method used for check the childModeState attribute conformity (return: bool)
                    check_childModeHomeIsSimple_conformity: method used for check the childModeHomeIsSimple attribute conformity (return: bool)
                    check_childModeItems_conformity: method used for check the childModeItems attribute conformity (return: bool)
                    check_childModeDailyTime_conformity: method used for check the childModeDailyTime attribute conformity (return: bool)
                    check_childModeWeekendTime_conformity: method used for check the childModeWeekendTime attribute conformity (return: bool)
                    check_childModeStartHour_conformity: method used for check the childModeStartHour attribute conformity (return: bool)
                    check_childModeEndHour_conformity: method used for check the childModeEndHour attribute conformity (return: bool)
                    check_childModeUsedDay_conformity: method used for check the childModeUsedDay attribute conformity (return: bool)
                    check_childModeUsedTime_conformity: method used for check the childModeUsedTime attribute conformity (return: bool)
                    check_childModeAllowedUntil_conformity: method used for check the childModeAllowedUntil attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                state methods:
                    is_enabled: method used for know if the limits are used (return: bool)
                    is_item_allowed: method used for know if the child can see something on its home page (return: bool (True if the home page is not limited))

                time methods:
                    get_today_time: method used for get the daily time of today (return: int (in minutes, 0: no limit))
                    get_used_time: method used for get the time already used today (return: float (in seconds))
                    add_used_time: method used for count a time in front of the screen (return: bool (False if the class is locked or if the time is not conform))
                    give_time: method used for give a time in addition, from now, also after the end of the daily time or of the hours (return: bool (False if the class is locked, if the time is not conform, or if there is no limit))
                    get_given_time: method used for get what is left of the time given by an adult (return: float (in seconds, 0 if nothing was given))
                    get_remaining_daily_time: method used for get what is left of the daily time (return: float (in seconds, CHILD_MODE_NO_LIMIT without daily time))
                    get_remaining_hours_time: method used for get the time before the end of the allowed hours (return: float (in seconds, 0 outside the hours, CHILD_MODE_NO_LIMIT without hours))
                    get_remaining_time: method used for get the time left before the end: the shortest of the daily time and of the hours, or the given time if it is longer (return: float (in seconds, 0 if the screen is refused, CHILD_MODE_NO_LIMIT without limit))
                    get_refusal_reason: method used for know if the screen is refused now, and why (return: str ("" if it is allowed, else CHILD_MODE_REASON_TIME or CHILD_MODE_REASON_HOURS))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, childModeUserName: str = "", childModeState: str = CHILD_MODE_STATE_ENABLED, childModeHomeIsSimple: bool = True, childModeItems: list = None, childModeDailyTime: int = 0, childModeWeekendTime: int = 0, childModeStartHour: str = "", childModeEndHour: str = "", childModeUsedDay: str = "", childModeUsedTime: float = 0, childModeAllowedUntil: str = "", id: int = 0, readOnly: bool = True, classType: str = "ChildMode", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ChildMode", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        # a list by default would be shared by all the children
        if childModeItems is None:
            childModeItems = []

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

            if MainClass.check_attribute_type_conformity(childModeUserName, str):
                if childModeState in CHILD_MODE_STATES:
                    if MainClass.check_attribute_type_conformity(childModeHomeIsSimple, bool):
                        if self.check_items_conformity(childModeItems):
                            if self.check_time_conformity(childModeDailyTime):
                                if self.check_time_conformity(childModeWeekendTime):
                                    if childModeStartHour == "" or self.check_hour_conformity(childModeStartHour):
                                        if childModeEndHour == "" or self.check_hour_conformity(childModeEndHour):
                                            if childModeUsedDay == "" or TimeTool.check_date_conformity(childModeUsedDay):
                                                if self.check_used_time_conformity(childModeUsedTime):
                                                    if childModeAllowedUntil == "" or TimeTool.check_iso_format_conformity(childModeAllowedUntil):
                                                        self._childModeUserName = childModeUserName
                                                        self._childModeState = childModeState
                                                        self._childModeHomeIsSimple = childModeHomeIsSimple
                                                        self._childModeItems = childModeItems
                                                        self._childModeDailyTime = childModeDailyTime
                                                        self._childModeWeekendTime = childModeWeekendTime
                                                        self._childModeStartHour = childModeStartHour
                                                        self._childModeEndHour = childModeEndHour
                                                        self._childModeUsedDay = childModeUsedDay
                                                        self._childModeUsedTime = childModeUsedTime
                                                        self._childModeAllowedUntil = childModeAllowedUntil
                                                    else:
                                                        raise TypeError("childModeAllowedUntil must be an iso text, or """)
                                                else:
                                                    raise TypeError("childModeUsedTime must be a positive number of seconds")
                                            else:
                                                raise TypeError("childModeUsedDay must be a day written like 2019-03-08, or """)
                                        else:
                                            raise TypeError("childModeEndHour must be an hour written like 07:30, or """)
                                    else:
                                        raise TypeError("childModeStartHour must be an hour written like 07:30, or """)
                                else:
                                    raise TypeError("childModeWeekendTime must be an int from 0 to MAX_CHILD_MODE_TIME")
                            else:
                                raise TypeError("childModeDailyTime must be an int from 0 to MAX_CHILD_MODE_TIME")
                        else:
                            raise TypeError("childModeItems must be a list of different texts")
                    else:
                        raise TypeError("childModeHomeIsSimple must be bool")
                else:
                    raise TypeError("childModeState must be one of CHILD_MODE_STATES")
            else:
                raise TypeError("childModeUserName must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_items_conformity(items):
        """
            method used for check if a value can be the list of the allowed things

                return:
                    bool
        """
        itemsAreConform = False

        if MainClass.check_attribute_type_conformity(items, list) and len(items) <= MAX_CHILD_MODE_ITEMS:
            if all(MainClass.check_attribute_type_conformity(item, str) and item != "" and item.isprintable() for item in items):
                itemsAreConform = len(set(items)) == len(items)

        return itemsAreConform

    @staticmethod
    def check_time_conformity(minutes):
        """
            method used for check if a value can be a daily time: a whole number of minutes, 24 hours maximum
            (python accepts True as the number 1: it is refused here)

                return:
                    bool
        """
        timeIsConform = False

        if MainClass.check_attribute_type_conformity(minutes, int) and MainClass.check_attribute_type_conformity(minutes, bool) == False:
            timeIsConform = 0 <= minutes <= MAX_CHILD_MODE_TIME

        return timeIsConform

    @staticmethod
    def check_hour_conformity(hour):
        """
            method used for check if a value can be an hour of the day, written like 07:30

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(hour, str) and re.fullmatch(r"([01][0-9]|2[0-3]):[0-5][0-9]", hour) is not None

    @staticmethod
    def check_used_time_conformity(usedTime):
        """
            method used for check if a value can be a used time

                return:
                    bool
        """
        return TimeTool.check_number_conformity(usedTime) and usedTime >= 0

    @staticmethod
    def get_hour_seconds(hour: str):
        """
            method used for get the number of seconds between midnight and an hour

                return:
                    int
        """
        hours, minutes = hour.split(":")

        return int(hours) * 3600 + int(minutes) * 60

    @staticmethod
    def get_local_datetime():
        """
            method used for get the date in the local time of the computer: the days and the hours are the ones of the clock on the wall

                return:
                    datetime
        """
        return TimeTool.get_current_utc_datetime().astimezone()

    ###Properties###
    @property
    def childModeUserName(self):
        return self._childModeUserName

    @childModeUserName.setter
    def childModeUserName(self, value):
        if self.readOnly == False:
            if MainClass.check_attribute_type_conformity(value, str):
                self._childModeUserName = value
                self.update_update_informations()
            else:
                raise TypeError("childModeUserName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def childModeState(self):
        return self._childModeState

    @childModeState.setter
    def childModeState(self, value):
        if self.readOnly == False:
            if value in CHILD_MODE_STATES:
                self._childModeState = value
                self.update_update_informations()
            else:
                raise TypeError("childModeState must be one of CHILD_MODE_STATES")
        else:
            raise PermissionError("readOnly class")

    @property
    def childModeHomeIsSimple(self):
        return self._childModeHomeIsSimple

    @childModeHomeIsSimple.setter
    def childModeHomeIsSimple(self, value):
        if self.readOnly == False:
            if MainClass.check_attribute_type_conformity(value, bool):
                self._childModeHomeIsSimple = value
                self.update_update_informations()
            else:
                raise TypeError("childModeHomeIsSimple must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def childModeItems(self):
        return self._childModeItems

    @childModeItems.setter
    def childModeItems(self, value):
        if self.readOnly == False:
            if self.check_items_conformity(value):
                self._childModeItems = value
                self.update_update_informations()
            else:
                raise TypeError("childModeItems must be a list of different texts")
        else:
            raise PermissionError("readOnly class")

    @property
    def childModeDailyTime(self):
        return self._childModeDailyTime

    @childModeDailyTime.setter
    def childModeDailyTime(self, value):
        if self.readOnly == False:
            if self.check_time_conformity(value):
                self._childModeDailyTime = value
                self.update_update_informations()
            else:
                raise TypeError("childModeDailyTime must be an int from 0 to MAX_CHILD_MODE_TIME")
        else:
            raise PermissionError("readOnly class")

    @property
    def childModeWeekendTime(self):
        return self._childModeWeekendTime

    @childModeWeekendTime.setter
    def childModeWeekendTime(self, value):
        if self.readOnly == False:
            if self.check_time_conformity(value):
                self._childModeWeekendTime = value
                self.update_update_informations()
            else:
                raise TypeError("childModeWeekendTime must be an int from 0 to MAX_CHILD_MODE_TIME")
        else:
            raise PermissionError("readOnly class")

    @property
    def childModeStartHour(self):
        return self._childModeStartHour

    @childModeStartHour.setter
    def childModeStartHour(self, value):
        if self.readOnly == False:
            if value == "" or self.check_hour_conformity(value):
                self._childModeStartHour = value
                self.update_update_informations()
            else:
                raise TypeError("childModeStartHour must be an hour written like 07:30, or """)
        else:
            raise PermissionError("readOnly class")

    @property
    def childModeEndHour(self):
        return self._childModeEndHour

    @childModeEndHour.setter
    def childModeEndHour(self, value):
        if self.readOnly == False:
            if value == "" or self.check_hour_conformity(value):
                self._childModeEndHour = value
                self.update_update_informations()
            else:
                raise TypeError("childModeEndHour must be an hour written like 07:30, or """)
        else:
            raise PermissionError("readOnly class")

    @property
    def childModeUsedDay(self):
        return self._childModeUsedDay

    @childModeUsedDay.setter
    def childModeUsedDay(self, value):
        if self.readOnly == False:
            if value == "" or TimeTool.check_date_conformity(value):
                self._childModeUsedDay = value
                self.update_update_informations()
            else:
                raise TypeError("childModeUsedDay must be a day written like 2019-03-08, or """)
        else:
            raise PermissionError("readOnly class")

    @property
    def childModeUsedTime(self):
        return self._childModeUsedTime

    @childModeUsedTime.setter
    def childModeUsedTime(self, value):
        if self.readOnly == False:
            if self.check_used_time_conformity(value):
                self._childModeUsedTime = value
                self.update_update_informations()
            else:
                raise TypeError("childModeUsedTime must be a positive number of seconds")
        else:
            raise PermissionError("readOnly class")

    @property
    def childModeAllowedUntil(self):
        return self._childModeAllowedUntil

    @childModeAllowedUntil.setter
    def childModeAllowedUntil(self, value):
        if self.readOnly == False:
            if value == "" or TimeTool.check_iso_format_conformity(value):
                self._childModeAllowedUntil = value
                self.update_update_informations()
            else:
                raise TypeError("childModeAllowedUntil must be an iso text, or """)
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_childModeUserName_conformity(self):
        """
            method used for check the childModeUserName attribute conformity

                return:
                    bool
        """
        childModeUserNameIsConform = False

        if MainClass.check_attribute_type_conformity(self.childModeUserName, str):
            childModeUserNameIsConform = True

        return childModeUserNameIsConform

    def check_childModeState_conformity(self):
        """
            method used for check the childModeState attribute conformity

                return:
                    bool
        """
        childModeStateIsConform = False

        if self.childModeState in CHILD_MODE_STATES:
            childModeStateIsConform = True

        return childModeStateIsConform

    def check_childModeHomeIsSimple_conformity(self):
        """
            method used for check the childModeHomeIsSimple attribute conformity

                return:
                    bool
        """
        childModeHomeIsSimpleIsConform = False

        if MainClass.check_attribute_type_conformity(self.childModeHomeIsSimple, bool):
            childModeHomeIsSimpleIsConform = True

        return childModeHomeIsSimpleIsConform

    def check_childModeItems_conformity(self):
        """
            method used for check the childModeItems attribute conformity

                return:
                    bool
        """
        childModeItemsIsConform = False

        if self.check_items_conformity(self.childModeItems):
            childModeItemsIsConform = True

        return childModeItemsIsConform

    def check_childModeDailyTime_conformity(self):
        """
            method used for check the childModeDailyTime attribute conformity

                return:
                    bool
        """
        childModeDailyTimeIsConform = False

        if self.check_time_conformity(self.childModeDailyTime):
            childModeDailyTimeIsConform = True

        return childModeDailyTimeIsConform

    def check_childModeWeekendTime_conformity(self):
        """
            method used for check the childModeWeekendTime attribute conformity

                return:
                    bool
        """
        childModeWeekendTimeIsConform = False

        if self.check_time_conformity(self.childModeWeekendTime):
            childModeWeekendTimeIsConform = True

        return childModeWeekendTimeIsConform

    def check_childModeStartHour_conformity(self):
        """
            method used for check the childModeStartHour attribute conformity

                return:
                    bool
        """
        childModeStartHourIsConform = False

        if self.childModeStartHour == "" or self.check_hour_conformity(self.childModeStartHour):
            childModeStartHourIsConform = True

        return childModeStartHourIsConform

    def check_childModeEndHour_conformity(self):
        """
            method used for check the childModeEndHour attribute conformity

                return:
                    bool
        """
        childModeEndHourIsConform = False

        if self.childModeEndHour == "" or self.check_hour_conformity(self.childModeEndHour):
            childModeEndHourIsConform = True

        return childModeEndHourIsConform

    def check_childModeUsedDay_conformity(self):
        """
            method used for check the childModeUsedDay attribute conformity

                return:
                    bool
        """
        childModeUsedDayIsConform = False

        if self.childModeUsedDay == "" or TimeTool.check_date_conformity(self.childModeUsedDay):
            childModeUsedDayIsConform = True

        return childModeUsedDayIsConform

    def check_childModeUsedTime_conformity(self):
        """
            method used for check the childModeUsedTime attribute conformity

                return:
                    bool
        """
        childModeUsedTimeIsConform = False

        if self.check_used_time_conformity(self.childModeUsedTime):
            childModeUsedTimeIsConform = True

        return childModeUsedTimeIsConform

    def check_childModeAllowedUntil_conformity(self):
        """
            method used for check the childModeAllowedUntil attribute conformity

                return:
                    bool
        """
        childModeAllowedUntilIsConform = False

        if self.childModeAllowedUntil == "" or TimeTool.check_iso_format_conformity(self.childModeAllowedUntil):
            childModeAllowedUntilIsConform = True

        return childModeAllowedUntilIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if all([self.check_childModeUserName_conformity(),
                    self.check_childModeState_conformity(),
                    self.check_childModeHomeIsSimple_conformity(),
                    self.check_childModeItems_conformity(),
                    self.check_childModeDailyTime_conformity(),
                    self.check_childModeWeekendTime_conformity(),
                    self.check_childModeStartHour_conformity(),
                    self.check_childModeEndHour_conformity(),
                    self.check_childModeUsedDay_conformity(),
                    self.check_childModeUsedTime_conformity(),
                    self.check_childModeAllowedUntil_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """state methods"""
    def is_enabled(self):
        """
            method used for know if the limits are used

                return:
                    bool
        """
        return self.childModeState == CHILD_MODE_STATE_ENABLED

    def is_item_allowed(self, item: str):
        """
            method used for know if the child can see something on its home page

                return:
                    bool (True if the home page is not limited)
        """
        return self.is_enabled() == False or self.childModeHomeIsSimple == False or item in self.childModeItems

    """time methods"""
    def get_today_time(self):
        """
            method used for get the daily time of today

                return:
                    int (in minutes, 0: no limit)
        """
        dailyTime = self.childModeDailyTime

        if ChildMode.get_local_datetime().weekday() in CHILD_MODE_WEEKEND_DAYS:
            dailyTime = self.childModeWeekendTime

        return dailyTime

    def get_used_time(self):
        """
            method used for get the time already used today
            (if the clock was put back, the time of the last day is kept: changing the date gives nothing)

                return:
                    float (in seconds)
        """
        usedTime = 0.0

        # the days are written year, month, day: the order of the texts is the order of the days
        if self.childModeUsedDay != "" and self.childModeUsedDay >= ChildMode.get_local_datetime().strftime("%Y-%m-%d"):
            usedTime = float(self.childModeUsedTime)

        return usedTime

    def add_used_time(self, seconds):
        """
            method used for count a time in front of the screen
            (see count_time of ChildModeManager for save it)

                return:
                    bool (False if the class is locked or if the time is not conform)
        """
        success = False

        if self.readOnly == False and ChildMode.check_used_time_conformity(seconds):
            usedTime = self.get_used_time() + seconds
            self.childModeUsedDay = max(self.childModeUsedDay, ChildMode.get_local_datetime().strftime("%Y-%m-%d"))
            self.childModeUsedTime = usedTime
            success = True

        return success

    def give_time(self, minutes: int):
        """
            method used for give a time in addition, from now, also after the end of the daily time or of the hours
            (see give_time of ChildModeManager for save it)

                return:
                    bool (False if the class is locked, if the time is not conform, or if there is no limit)
        """
        success = False

        if self.readOnly == False and ChildMode.check_time_conformity(minutes) and minutes > 0:
            remainingTime = self.get_remaining_time()

            if remainingTime != CHILD_MODE_NO_LIMIT:
                endDatetime = TimeTool.add_duration(TimeTool.get_current_utc_datetime(), seconds=remainingTime + minutes * 60)
                self.childModeAllowedUntil = TimeTool.datetime_to_iso_format(endDatetime, useUtc=True)
                success = True

        return success

    def get_given_time(self):
        """
            method used for get what is left of the time given by an adult

                return:
                    float (in seconds, 0 if nothing was given)
        """
        givenTime = 0.0

        if self.childModeAllowedUntil != "":
            endDatetime = TimeTool.iso_format_to_datetime(self.childModeAllowedUntil)

            if endDatetime is not None:
                # a clock put back never gives more than one day
                givenTime = min(MAX_CHILD_MODE_TIME * 60.0, max(0.0, TimeTool.get_seconds_between(TimeTool.get_current_utc_datetime(), endDatetime)))

        return givenTime

    def get_remaining_daily_time(self):
        """
            method used for get what is left of the daily time

                return:
                    float (in seconds, CHILD_MODE_NO_LIMIT without daily time)
        """
        remainingTime = CHILD_MODE_NO_LIMIT

        if self.get_today_time() > 0:
            remainingTime = max(0.0, self.get_today_time() * 60.0 - self.get_used_time())

        return remainingTime

    def get_remaining_hours_time(self):
        """
            method used for get the time before the end of the allowed hours
            (without start: from midnight, without end: until midnight. From 20:00 to 07:00: the night)

                return:
                    float (in seconds, 0 outside the hours, CHILD_MODE_NO_LIMIT without hours)
        """
        remainingTime = CHILD_MODE_NO_LIMIT

        if self.childModeStartHour != "" or self.childModeEndHour != "":
            now = ChildMode.get_local_datetime()
            currentTime = now.hour * 3600 + now.minute * 60 + now.second
            startTime = ChildMode.get_hour_seconds(self.childModeStartHour or "00:00")
            endTime = 86400

            if self.childModeEndHour != "":
                endTime = ChildMode.get_hour_seconds(self.childModeEndHour)

            remainingTime = 0.0

            if startTime < endTime:
                if startTime <= currentTime < endTime:
                    remainingTime = float(endTime - currentTime)

            # the hours go past midnight
            elif currentTime >= startTime:
                remainingTime = float(86400 - currentTime + endTime)
            elif currentTime < endTime:
                remainingTime = float(endTime - currentTime)

        return remainingTime

    def get_remaining_time(self):
        """
            method used for get the time left before the end: the shortest of the daily time and of the hours, or the given time if it is longer

                return:
                    float (in seconds, 0 if the screen is refused, CHILD_MODE_NO_LIMIT without limit)
        """
        remainingTime = CHILD_MODE_NO_LIMIT

        if self.is_enabled():
            limits = [limit for limit in (self.get_remaining_daily_time(), self.get_remaining_hours_time()) if limit != CHILD_MODE_NO_LIMIT]

            if limits != []:
                remainingTime = max(min(limits), self.get_given_time())

        return remainingTime

    def get_refusal_reason(self):
        """
            method used for know if the screen is refused now, and why

                return:
                    str ("" if it is allowed, else CHILD_MODE_REASON_TIME or CHILD_MODE_REASON_HOURS)
        """
        reason = ""

        if self.get_remaining_time() == 0:
            reason = CHILD_MODE_REASON_TIME

            if self.get_remaining_hours_time() == 0:
                reason = CHILD_MODE_REASON_HOURS

        return reason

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
                for key in ["childModeUserName", "childModeState", "childModeHomeIsSimple", "childModeItems", "childModeDailyTime", "childModeWeekendTime", "childModeStartHour", "childModeEndHour", "childModeUsedDay", "childModeUsedTime", "childModeAllowedUntil"]:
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
                    'childModeUserName': self.childModeUserName,
                    'childModeState': self.childModeState,
                    'childModeHomeIsSimple': self.childModeHomeIsSimple,
                    'childModeItems': self.childModeItems,
                    'childModeDailyTime': self.childModeDailyTime,
                    'childModeWeekendTime': self.childModeWeekendTime,
                    'childModeStartHour': self.childModeStartHour,
                    'childModeEndHour': self.childModeEndHour,
                    'childModeUsedDay': self.childModeUsedDay,
                    'childModeUsedTime': self.childModeUsedTime,
                    'childModeAllowedUntil': self.childModeAllowedUntil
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
                    self.childModeUserName = data['childModeUserName']
                    self.childModeState = data['childModeState']
                    self.childModeHomeIsSimple = data['childModeHomeIsSimple']
                    self.childModeItems = data['childModeItems']
                    self.childModeDailyTime = data['childModeDailyTime']
                    self.childModeWeekendTime = data['childModeWeekendTime']
                    self.childModeStartHour = data['childModeStartHour']
                    self.childModeEndHour = data['childModeEndHour']
                    self.childModeUsedDay = data['childModeUsedDay']
                    self.childModeUsedTime = data['childModeUsedTime']
                    self.childModeAllowedUntil = data['childModeAllowedUntil']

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
                childModeUserName: {self.childModeUserName}\n\
                childModeState: {self.childModeState}\n\
                childModeHomeIsSimple: {self.childModeHomeIsSimple}\n\
                childModeItems: {self.childModeItems}\n\
                childModeDailyTime: {self.childModeDailyTime}\n\
                childModeWeekendTime: {self.childModeWeekendTime}\n\
                childModeStartHour: {self.childModeStartHour}\n\
                childModeEndHour: {self.childModeEndHour}\n\
                childModeUsedDay: {self.childModeUsedDay}\n\
                childModeUsedTime: {self.childModeUsedTime}\n\
                childModeAllowedUntil: {self.childModeAllowedUntil}\n")
        else:
            return NOT_CONFORM_TEXT
