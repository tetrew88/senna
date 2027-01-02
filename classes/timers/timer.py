"""extra import"""
import math

"""core imports"""
from globalValues import MAX_TIMER_DURATION
from globalValues import MAX_TIMER_NAME_LENGTH
from globalValues import TIMER_STATE_FINISHED
from globalValues import TIMER_STATE_PAUSED
from globalValues import TIMER_STATE_READY
from globalValues import TIMER_STATE_RUNNING
from globalValues import TIMER_STATES
from classes.mainClass import *
from classes.tools.timeTools.timeTool import TimeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of timer"
BASIC_CLASS_DESCRIPTION = "class which describes a countdown: ten minutes for the pasta, one hour for the washing machine..."

class Timer(MainClass):
    """
        class which describes a countdown: ten minutes for the pasta, one hour for the washing machine...:

            a running timer keeps the date of its end: it stays right if senna is stopped then started again
            it does not call anybody: TimerManager looks at the timers and says when one is finished

            example:
                timer = Timer(timerName="Pâtes", timerDuration=600, readOnly=False)
                timer.start()
                timer.get_remaining_time()       # 600.0, then less and less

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
                timerName: str
                timerDuration: int
                timerState: str
                timerEndDate: str
                timerPausedTime: float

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

                timer informations:
                    timerName: name shown to the user, "" for a timer without name (str)
                    timerDuration: complete duration, in seconds (int)
                    timerState: state of the timer, one of TIMER_STATES: ready, running, paused, finished (str)
                    timerEndDate: date of the end of a running timer, in UTC, "" if it is not running (str)
                    timerPausedTime: time which was left when the timer was paused, in seconds (float)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Timer)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Timer)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Timer)
                    check_name_conformity: method used for check if a value can be the name of a timer: a text of 1 to 50 visible characters (return: bool)
                    check_duration_conformity: method used for check if a value can be a duration: a whole number of seconds, 24 hours maximum (return: bool)
                    check_paused_time_conformity: method used for check if a value can be the time left of a paused timer (return: bool)

                check methods:
                    check_timerName_conformity: method used for check the timerName attribute conformity (return: bool)
                    check_timerDuration_conformity: method used for check the timerDuration attribute conformity (return: bool)
                    check_timerState_conformity: method used for check the timerState attribute conformity (return: bool)
                    check_timerEndDate_conformity: method used for check the timerEndDate attribute conformity (return: bool)
                    check_timerPausedTime_conformity: method used for check the timerPausedTime attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                countdown methods:
                    start: method used for start the countdown, or continue it after a pause (a finished timer starts again from its complete duration) (return: bool (False if the class is locked or if the timer is already running))
                    pause: method used for stop the countdown and keep the time left (return: bool (False if the class is locked or if the timer is not running))
                    reset: method used for stop the countdown and come back to the complete duration (return: bool (False if the class is locked))
                    finish: method used for note that the countdown is finished (return: bool (False if the class is locked, if the timer is not running, or if there is still time left))
                    get_remaining_time: method used for get the time left (return: float (in seconds, 0 if the timer is finished))
                    is_time_over: method used for know if a running timer has no time left: it is then ready to be finished (return: bool)
                    get_remaining_text: method used for get the time left, ready to be shown (a second already started is counted: "0:01" and not "0:00" before the end) (return: str (example: "9:59", "1:00:00"))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, timerName: str = "", timerDuration: int = 60, timerState: str = TIMER_STATE_READY, timerEndDate: str = "", timerPausedTime: float = 0, id: int = 0, readOnly: bool = True, classType: str = "Timer", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Timer", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if timerName == "" or self.check_name_conformity(timerName):
                if self.check_duration_conformity(timerDuration):
                    if timerState in TIMER_STATES:
                        if timerEndDate == "" or TimeTool.check_iso_format_conformity(timerEndDate):
                            if self.check_paused_time_conformity(timerPausedTime):
                                self._timerName = timerName
                                self._timerDuration = timerDuration
                                self._timerState = timerState
                                self._timerEndDate = timerEndDate
                                self._timerPausedTime = timerPausedTime
                            else:
                                raise TypeError("timerPausedTime must be a number of seconds")
                        else:
                            raise TypeError("timerEndDate must be an iso text, or """)
                    else:
                        raise TypeError("timerState must be one of TIMER_STATES")
                else:
                    raise TypeError("timerDuration must be an int from 1 to MAX_TIMER_DURATION")
            else:
                raise TypeError("timerName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a timer: a text of 1 to 50 visible characters
            (the name is written in the log: a line break would allow to write a false line)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if 0 < len(name) <= MAX_TIMER_NAME_LENGTH and name.isprintable() and name.strip() == name:
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_duration_conformity(duration):
        """
            method used for check if a value can be a duration: a whole number of seconds, 24 hours maximum
            (python accepts True as the number 1: it is refused here)

                return:
                    bool
        """
        durationIsConform = False

        if MainClass.check_attribute_type_conformity(duration, int) and MainClass.check_attribute_type_conformity(duration, bool) == False:
            if 1 <= duration <= MAX_TIMER_DURATION:
                durationIsConform = True

        return durationIsConform

    @staticmethod
    def check_paused_time_conformity(pausedTime):
        """
            method used for check if a value can be the time left of a paused timer

                return:
                    bool
        """
        return TimeTool.check_number_conformity(pausedTime) and 0 <= pausedTime <= MAX_TIMER_DURATION

    ###Properties###
    @property
    def timerName(self):
        return self._timerName

    @timerName.setter
    def timerName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._timerName = value
                self.update_update_informations()
            else:
                raise TypeError("timerName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def timerDuration(self):
        return self._timerDuration

    @timerDuration.setter
    def timerDuration(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                self._timerDuration = value
                self.update_update_informations()
            else:
                raise TypeError("timerDuration must be an int from 1 to MAX_TIMER_DURATION")
        else:
            raise PermissionError("readOnly class")

    @property
    def timerState(self):
        return self._timerState

    @timerState.setter
    def timerState(self, value):
        if self.readOnly == False:
            if value in TIMER_STATES:
                self._timerState = value
                self.update_update_informations()
            else:
                raise TypeError("timerState must be one of TIMER_STATES")
        else:
            raise PermissionError("readOnly class")

    @property
    def timerEndDate(self):
        return self._timerEndDate

    @timerEndDate.setter
    def timerEndDate(self, value):
        if self.readOnly == False:
            if value == "" or TimeTool.check_iso_format_conformity(value):
                self._timerEndDate = value
                self.update_update_informations()
            else:
                raise TypeError("timerEndDate must be an iso text, or """)
        else:
            raise PermissionError("readOnly class")

    @property
    def timerPausedTime(self):
        return self._timerPausedTime

    @timerPausedTime.setter
    def timerPausedTime(self, value):
        if self.readOnly == False:
            if self.check_paused_time_conformity(value):
                self._timerPausedTime = value
                self.update_update_informations()
            else:
                raise TypeError("timerPausedTime must be a number of seconds")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_timerName_conformity(self):
        """
            method used for check the timerName attribute conformity

                return:
                    bool
        """
        timerNameIsConform = False

        if self.timerName == "" or self.check_name_conformity(self.timerName):
            timerNameIsConform = True

        return timerNameIsConform

    def check_timerDuration_conformity(self):
        """
            method used for check the timerDuration attribute conformity

                return:
                    bool
        """
        timerDurationIsConform = False

        if self.check_duration_conformity(self.timerDuration):
            timerDurationIsConform = True

        return timerDurationIsConform

    def check_timerState_conformity(self):
        """
            method used for check the timerState attribute conformity

                return:
                    bool
        """
        timerStateIsConform = False

        if self.timerState in TIMER_STATES:
            timerStateIsConform = True

        return timerStateIsConform

    def check_timerEndDate_conformity(self):
        """
            method used for check the timerEndDate attribute conformity

                return:
                    bool
        """
        timerEndDateIsConform = False

        if self.timerEndDate == "" or TimeTool.check_iso_format_conformity(self.timerEndDate):
            timerEndDateIsConform = True

        return timerEndDateIsConform

    def check_timerPausedTime_conformity(self):
        """
            method used for check the timerPausedTime attribute conformity

                return:
                    bool
        """
        timerPausedTimeIsConform = False

        if self.check_paused_time_conformity(self.timerPausedTime):
            timerPausedTimeIsConform = True

        return timerPausedTimeIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if all([self.check_timerName_conformity(),
                    self.check_timerDuration_conformity(),
                    self.check_timerState_conformity(),
                    self.check_timerEndDate_conformity(),
                    self.check_timerPausedTime_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """countdown methods"""
    def start(self):
        """
            method used for start the countdown, or continue it after a pause (a finished timer starts again from its complete duration)
            (see start_timer of TimerManager for save it)

                return:
                    bool (False if the class is locked or if the timer is already running)
        """
        success = False

        if self.readOnly == False and self.timerState != TIMER_STATE_RUNNING:
            remainingTime = self.timerDuration

            if self.timerState == TIMER_STATE_PAUSED:
                remainingTime = self.timerPausedTime

            self.timerEndDate = TimeTool.datetime_to_iso_format(TimeTool.add_duration(TimeTool.get_current_utc_datetime(), seconds=remainingTime), useUtc=True)
            self.timerPausedTime = 0
            self.timerState = TIMER_STATE_RUNNING
            success = True

        return success

    def pause(self):
        """
            method used for stop the countdown and keep the time left

                return:
                    bool (False if the class is locked or if the timer is not running)
        """
        success = False

        if self.readOnly == False and self.timerState == TIMER_STATE_RUNNING:
            self.timerPausedTime = self.get_remaining_time()
            self.timerEndDate = ""
            self.timerState = TIMER_STATE_PAUSED
            success = True

        return success

    def reset(self):
        """
            method used for stop the countdown and come back to the complete duration

                return:
                    bool (False if the class is locked)
        """
        success = False

        if self.readOnly == False:
            self.timerEndDate = ""
            self.timerPausedTime = 0
            self.timerState = TIMER_STATE_READY
            success = True

        return success

    def finish(self):
        """
            method used for note that the countdown is finished

                return:
                    bool (False if the class is locked, if the timer is not running, or if there is still time left)
        """
        success = False

        if self.readOnly == False and self.is_time_over():
            self.timerEndDate = ""
            self.timerState = TIMER_STATE_FINISHED
            success = True

        return success

    def get_remaining_time(self):
        """
            method used for get the time left
            (if the clock of the computer was put back, the time left is never longer than the complete duration)

                return:
                    float (in seconds, 0 if the timer is finished)
        """
        remainingTime = float(self.timerDuration)

        if self.timerState == TIMER_STATE_RUNNING:
            endDatetime = TimeTool.iso_format_to_datetime(self.timerEndDate)
            remainingTime = 0.0

            if endDatetime is not None:
                remainingTime = min(float(self.timerDuration), max(0.0, TimeTool.get_seconds_between(TimeTool.get_current_utc_datetime(), endDatetime)))

        elif self.timerState == TIMER_STATE_PAUSED:
            remainingTime = float(self.timerPausedTime)

        elif self.timerState == TIMER_STATE_FINISHED:
            remainingTime = 0.0

        return remainingTime

    def is_time_over(self):
        """
            method used for know if a running timer has no time left: it is then ready to be finished

                return:
                    bool
        """
        return self.timerState == TIMER_STATE_RUNNING and self.get_remaining_time() <= 0

    def get_remaining_text(self):
        """
            method used for get the time left, ready to be shown (a second already started is counted: "0:01" and not "0:00" before the end)

                return:
                    str (example: "9:59", "1:00:00")
        """
        seconds = math.ceil(self.get_remaining_time())
        hours = seconds // 3600
        minutes = seconds % 3600 // 60
        text = f"{minutes}:{seconds % 60:02d}"

        if hours > 0:
            text = f"{hours}:{minutes:02d}:{seconds % 60:02d}"

        return text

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
                for key in ["timerName", "timerDuration", "timerState", "timerEndDate", "timerPausedTime"]:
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
                    'timerName': self.timerName,
                    'timerDuration': self.timerDuration,
                    'timerState': self.timerState,
                    'timerEndDate': self.timerEndDate,
                    'timerPausedTime': self.timerPausedTime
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
                    self.timerName = data['timerName']
                    self.timerDuration = data['timerDuration']
                    self.timerState = data['timerState']
                    self.timerEndDate = data['timerEndDate']
                    self.timerPausedTime = data['timerPausedTime']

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
                timerName: {self.timerName}\n\
                timerDuration: {self.timerDuration}\n\
                timerState: {self.timerState}\n\
                timerEndDate: {self.timerEndDate}\n\
                timerPausedTime: {self.timerPausedTime}\n")
        else:
            return NOT_CONFORM_TEXT
