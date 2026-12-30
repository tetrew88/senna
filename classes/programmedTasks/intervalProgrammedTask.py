"""extra import"""
from datetime import datetime

"""core imports"""
from globalValues import SECONDS_PER_HOUR
from classes.programmedTasks.programmedTask import *

"""basic values"""
BASIC_DESCRIPTION = "instance of interval programmed task"
BASIC_CLASS_DESCRIPTION = "class which describes a task repeated regularly"

class IntervalProgrammedTask(ProgrammedTask):
    """
        class which describes a task repeated regularly (read the temperature every 10 minutes...)

            the executions are counted from intervalProgrammedTaskStartDatetime: a late execution or a restart of the program does not move the next ones
                every 10 minutes from 14:00 -> 14:10, 14:20, 14:30...

            example:
                task = IntervalProgrammedTask(intervalProgrammedTaskSeconds=10 * SECONDS_PER_MINUTE, programmedTaskName="temperature", programmedTaskAction="readTemperature", readOnly=False)

            heritage:
                MainClass
                ProgrammedTask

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

                programmedTaskName: str
                programmedTaskAction: str
                programmedTaskActionParameters: dict
                programmedTaskIsCaughtUp: bool

                intervalProgrammedTaskSeconds: int
                intervalProgrammedTaskStartDatetime: datetime (None: the current datetime)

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

                programmed task informations:
                    programmedTaskName: name of the task, chosen by the user, "" if it is unknown (str)
                    programmedTaskAction: name of the action to launch, the program gives the function which has this name: a function can not be saved, its name can (str)
                    programmedTaskActionParameters: values given to the action, only values which can be saved in json (dict)
                    programmedTaskIsCaughtUp: True: a missed execution (computer off) is done as soon as possible, False: it is forgotten (bool)

                execution informations:
                    programmedTaskState: state of the task (str: waiting, running, crashed, finished) (readonly)
                    programmedTaskExecutionsCount: number of executions started (int) (readonly)
                    programmedTaskLastErrorName: name of the class of the error of the last execution, "" if it has succeeded (str, example: "ZeroDivisionError") (readonly)
                    programmedTaskLastExecutionDatetime: datetime of the start of the last execution, in UTC (datetime (None: never executed)) (readonly)
                    programmedTaskLastExecutionDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime, "" if it is None (str) (readonly)
                    strProgrammedTaskLastExecutionDatetime: text in the local time of the computer, "" if it is None (str) (readonly)
                    programmedTaskNextExecutionDatetime: datetime of the next execution, in UTC (datetime (None: no more execution)) (readonly)
                    programmedTaskNextExecutionDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime, "" if it is None (str) (readonly)
                    strProgrammedTaskNextExecutionDatetime: text in the local time of the computer, "" if it is None (str) (readonly)

                interval informations:
                    intervalProgrammedTaskSeconds: number of seconds between two executions (int, 1 second to 10 years)
                    intervalProgrammedTaskStartDatetime: datetime from which the executions are counted, in UTC, it is the first execution if it is in the future (datetime)
                    intervalProgrammedTaskStartDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: IntervalProgrammedTask)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: IntervalProgrammedTask)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: IntervalProgrammedTask)

                check methods:
                    check_intervalProgrammedTaskSeconds_conformity: method used for check the conformity of the intervalProgrammedTaskSeconds attribute (return: bool)
                    check_intervalProgrammedTaskStartDatetime_conformity: method used for check the conformity of the intervalProgrammedTaskStartDatetime attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                planning methods:
                    get_next_execution_datetime: method used for calculate the next execution: the start, plus a whole number of intervals (return: datetime (None: no more execution))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, intervalProgrammedTaskSeconds: int = SECONDS_PER_HOUR, intervalProgrammedTaskStartDatetime: datetime = None, programmedTaskName: str = "", programmedTaskAction: str = "", programmedTaskActionParameters: dict = None, programmedTaskIsCaughtUp: bool = False, id: int = 0, readOnly: bool = True, classType: str = "IntervalProgrammedTask", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "IntervalProgrammedTask", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ProgrammedTask.__init__(self,
                                    programmedTaskName=programmedTaskName,
                                    programmedTaskAction=programmedTaskAction,
                                    programmedTaskActionParameters=programmedTaskActionParameters,
                                    programmedTaskIsCaughtUp=programmedTaskIsCaughtUp,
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

            if intervalProgrammedTaskStartDatetime is None:
                intervalProgrammedTaskStartDatetime = self.get_current_datetime()

            if ProgrammedTaskTool.check_interval_conformity(intervalProgrammedTaskSeconds):
                # None if the value is not a datetime
                if self.get_utc_datetime(intervalProgrammedTaskStartDatetime) is not None:
                    self._intervalProgrammedTaskSeconds = intervalProgrammedTaskSeconds
                    self._intervalProgrammedTaskStartDatetime = self.get_utc_datetime(intervalProgrammedTaskStartDatetime)

                    # the planning is known now
                    self.update_next_execution_datetime()
                else:
                    raise TypeError("intervalProgrammedTaskStartDatetime must be datetime")
            else:
                raise TypeError("intervalProgrammedTaskSeconds must be a number of seconds, 1 second to 10 years")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def intervalProgrammedTaskSeconds(self):
        return self._intervalProgrammedTaskSeconds

    @intervalProgrammedTaskSeconds.setter
    def intervalProgrammedTaskSeconds(self, value):
        if self.readOnly == False:
            if ProgrammedTaskTool.check_interval_conformity(value):
                self._intervalProgrammedTaskSeconds = value

                # the planning has changed: the next execution too
                self.update_next_execution_datetime()
                self.update_update_informations()
            else:
                raise TypeError("intervalProgrammedTaskSeconds must be a number of seconds, 1 second to 10 years")
        else:
            raise PermissionError("readOnly class")

    @property
    def intervalProgrammedTaskStartDatetime(self):
        return self._intervalProgrammedTaskStartDatetime

    @intervalProgrammedTaskStartDatetime.setter
    def intervalProgrammedTaskStartDatetime(self, value):
        if self.readOnly == False:
            if self.get_utc_datetime(value) is not None:
                self._intervalProgrammedTaskStartDatetime = self.get_utc_datetime(value)

                # the planning has changed: the next execution too
                self.update_next_execution_datetime()
                self.update_update_informations()
            else:
                raise TypeError("intervalProgrammedTaskStartDatetime must be datetime")
        else:
            raise PermissionError("readOnly class")

    @property
    def intervalProgrammedTaskStartDatetimeIsoFormat(self):
        return self.get_iso_format(self.intervalProgrammedTaskStartDatetime)

    @intervalProgrammedTaskStartDatetimeIsoFormat.setter
    def intervalProgrammedTaskStartDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_intervalProgrammedTaskSeconds_conformity(self):
        """
            method used for check the intervalProgrammedTaskSeconds attribute conformity

                return:
                    bool
        """
        intervalProgrammedTaskSecondsIsConform = False

        if ProgrammedTaskTool.check_interval_conformity(self.intervalProgrammedTaskSeconds):
            intervalProgrammedTaskSecondsIsConform = True

        return intervalProgrammedTaskSecondsIsConform

    def check_intervalProgrammedTaskStartDatetime_conformity(self):
        """
            method used for check the intervalProgrammedTaskStartDatetime attribute conformity

                return:
                    bool
        """
        intervalProgrammedTaskStartDatetimeIsConform = False

        if self.check_attribute_type_conformity(self.intervalProgrammedTaskStartDatetime, datetime):
            intervalProgrammedTaskStartDatetimeIsConform = True

        return intervalProgrammedTaskStartDatetimeIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ProgrammedTask.check_attributes_conformity(self):
            if (self.check_intervalProgrammedTaskSeconds_conformity()
                    and self.check_intervalProgrammedTaskStartDatetime_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """planning methods"""
    def get_next_execution_datetime(self, afterDatetime: datetime):
        """
            method used for calculate the next execution, always after afterDatetime: the start, plus a whole number of intervals

                return:
                    datetime (None: no more execution)
        """
        return ProgrammedTaskTool.get_next_interval_datetime(self.intervalProgrammedTaskSeconds, self.intervalProgrammedTaskStartDatetime, afterDatetime)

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
                    if key == "intervalProgrammedTaskSeconds":
                        self.intervalProgrammedTaskSeconds = updateData[key]
                        success = True

                    elif key == "intervalProgrammedTaskStartDatetime":
                        self.intervalProgrammedTaskStartDatetime = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ProgrammedTask.update(self, updateData):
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
            superData = ProgrammedTask.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'intervalProgrammedTaskSeconds': self.intervalProgrammedTaskSeconds,
                    'intervalProgrammedTaskStartDatetimeIsoFormat': self.intervalProgrammedTaskStartDatetimeIsoFormat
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
                    self.intervalProgrammedTaskSeconds = data['intervalProgrammedTaskSeconds']
                    self.intervalProgrammedTaskStartDatetime = self.get_utc_datetime_from_iso_format(data['intervalProgrammedTaskStartDatetimeIsoFormat'])

                    if ProgrammedTask.from_dict(self, data):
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
            return (f"{ProgrammedTask.__str__(self)}\
                intervalProgrammedTaskSeconds: {self.intervalProgrammedTaskSeconds}\n\
                intervalProgrammedTaskStartDatetimeIsoFormat: {self.intervalProgrammedTaskStartDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT