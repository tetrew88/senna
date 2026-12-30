"""extra import"""
import copy
import json
from datetime import datetime, timedelta

"""core imports"""
from globalValues import MAX_PROGRAMMED_TASK_NAME_LENGTH
from globalValues import PROGRAMMED_TASK_WAITING
from globalValues import PROGRAMMED_TASK_RUNNING
from globalValues import PROGRAMMED_TASK_CRASHED
from globalValues import PROGRAMMED_TASK_FINISHED
from globalValues import PROGRAMMED_TASK_STATES
from globalValues import PROGRAMMED_TASK_MAXIMUM_DELAY
from classes.mainClass import *
from classes.tools.programmedTaskTools.programmedTaskTool import ProgrammedTaskTool
from classes.tools.timeTools.timeTool import TimeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of programmed task"
BASIC_CLASS_DESCRIPTION = "class mother of all the programmed tasks"

class ProgrammedTask(MainClass):
    """
        class mother of all the programmed tasks: an action launched by itself at the right moment (close the shutters at 22:00, save the files every hour...)

            the task knows what to launch (the name of an action) and when, but it launches nothing by itself:
                the program which manages the tasks looks at is_due, calls start_execution, launches the action, then calls end_execution

            daughters, one by way of planning:
                DailyProgrammedTask: every day at the same hour
                IntervalProgrammedTask: repeated regularly, for example every 10 minutes

            a daughter only writes get_next_execution_datetime, all the rest is written here

            example of mod, a new way of planning (the cron text is kept in extraData: no attribute to add):
                class CronTask(ProgrammedTask):
                    def get_next_execution_datetime(self, afterDatetime):
                        return ProgrammedTaskTool.get_next_cron_datetime(self.extraData.get("cron", ""), afterDatetime)

                task = CronTask(programmedTaskName="poubelles", programmedTaskAction="sendReminder", extraData={"cron": "0 19 * * tue"}, readOnly=False)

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

                programmedTaskName: str
                programmedTaskAction: str
                programmedTaskActionParameters: dict
                programmedTaskIsCaughtUp: bool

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
                    check_name_conformity: method used for check if a value can be the name of a task or of an action (return: bool)
                    check_parameters_conformity: method used for check if a value can be the parameters of an action (return: bool)
                    get_current_datetime: method used by the class for get a given datetime in UTC, or the current one (return: datetime)
                    get_iso_format: method used for get the iso text of an optional datetime (return: str ("" if there is no datetime))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProgrammedTask)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProgrammedTask)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProgrammedTask)

                check methods:
                    check_programmedTaskName_conformity: method used for check the conformity of the programmedTaskName attribute (return: bool)
                    check_programmedTaskAction_conformity: method used for check the conformity of the programmedTaskAction attribute (return: bool)
                    check_programmedTaskActionParameters_conformity: method used for check the conformity of the programmedTaskActionParameters attribute (return: bool)
                    check_programmedTaskIsCaughtUp_conformity: method used for check the conformity of the programmedTaskIsCaughtUp attribute (return: bool)
                    check_execution_informations_conformity: method used for check the conformity of the informations of the executions (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                planning methods:
                    get_next_execution_datetime: method written by each daughter, calculate the next execution (return: datetime (None: no more execution))
                    is_missed: method used for know if the next execution is too late (return: bool)
                    is_due: method used for know if the task must be executed now (return: bool)

                execution methods:
                    start_execution: method used for tell that the action is launched, the next execution is planned (return: bool)
                    end_execution: method used for tell that the action is ended, with or without error (return: bool)
                    cancel_execution: method used for forget an execution which will never end, example: the program was stopped during the action (return: bool)
                    skip_execution: method used for forget the planned execution and plan the next one (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)
                    update_next_execution_datetime: used by the class for plan the next execution

                restore methods:
                    restore_informations: method used for restore the saved informations of the class, called by __init_from_dict__ (return: bool)
                    restore_execution_informations: method used for restore the informations of the executions from a dict (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (a task which has crashed is not stopped: its next execution is still planned)
            (the parameters of the action must never contain a password: they are saved with the task)
    """

    def __init__(self, programmedTaskName: str = "", programmedTaskAction: str = "", programmedTaskActionParameters: dict = None, programmedTaskIsCaughtUp: bool = False, id: int = 0, readOnly: bool = True, classType: str = "ProgrammedTask", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProgrammedTask", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if programmedTaskActionParameters is None:
                programmedTaskActionParameters = {}

            if programmedTaskName == "" or self.check_name_conformity(programmedTaskName):
                if programmedTaskAction == "" or self.check_name_conformity(programmedTaskAction):
                    if self.check_parameters_conformity(programmedTaskActionParameters):
                        if self.check_attribute_type_conformity(programmedTaskIsCaughtUp, bool):
                            self._programmedTaskName = programmedTaskName
                            self._programmedTaskAction = programmedTaskAction
                            # copy: the dict given can be changed later without effect on the task
                            self._programmedTaskActionParameters = copy.deepcopy(programmedTaskActionParameters)
                            self._programmedTaskIsCaughtUp = programmedTaskIsCaughtUp
                            self._programmedTaskState = PROGRAMMED_TASK_WAITING
                            self._programmedTaskExecutionsCount = 0
                            self._programmedTaskLastErrorName = ""
                            self._programmedTaskLastExecutionDatetime = None
                            self._programmedTaskNextExecutionDatetime = None

                            # a daughter with its own attributes calls it again at the end of its __init__
                            self.update_next_execution_datetime()
                        else:
                            raise TypeError("programmedTaskIsCaughtUp must be bool")
                    else:
                        raise TypeError("programmedTaskActionParameters must be dict with only values which can be saved in json")
                else:
                    raise TypeError("programmedTaskAction must be a short text without invisible character")
            else:
                raise TypeError("programmedTaskName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a task or of an action: a text of 1 to 100 visible characters
            (the names are written in the logs: a line break would allow to write a false line)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if 0 < len(name) <= MAX_PROGRAMMED_TASK_NAME_LENGTH and name.isprintable() and name.strip() == name:
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_parameters_conformity(parameters):
        """
            method used for check if a value can be the parameters of an action: a dict which is the same after a save in json
            (a function, a class or a tuple would be lost or changed at the restart of the program: they are refused)

                return:
                    bool
        """
        parametersAreConform = False

        if MainClass.check_attribute_type_conformity(parameters, dict):
            try:
                # allow_nan: the infinite numbers do not exist in json
                if json.loads(json.dumps(parameters, allow_nan=False)) == parameters:
                    parametersAreConform = True
            except Exception as error:
                parametersAreConform = False

        return parametersAreConform

    @staticmethod
    def get_iso_format(value: datetime):
        """
            method used for get the iso text of an optional datetime

                return:
                    str ("" if there is no datetime)
        """
        isoFormat = ""

        if value is not None:
            isoFormat = value.isoformat()

        return isoFormat

    @staticmethod
    def get_current_datetime(value: datetime = None):
        """
            method used by the class for get in UTC the datetime given to its methods, or the current datetime if there is none

                return:
                    datetime
        """
        currentDatetime = MainClass.get_utc_datetime(value)

        if currentDatetime is None:
            currentDatetime = TimeTool.get_current_utc_datetime()

        return currentDatetime

    ###Properties###
    @property
    def isActive(self):
        return self._isActive

    @isActive.setter
    def isActive(self, value):
        wasActive = self._isActive

        # same checks as all the classes
        MainClass.isActive.fset(self, value)

        # the executions planned while the task was disabled are not missed: nobody wanted them
        if wasActive == False and value == True:
            self.update_next_execution_datetime()

    @property
    def programmedTaskName(self):
        return self._programmedTaskName

    @programmedTaskName.setter
    def programmedTaskName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._programmedTaskName = value
                self.update_update_informations()
            else:
                raise TypeError("programmedTaskName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def programmedTaskAction(self):
        return self._programmedTaskAction

    @programmedTaskAction.setter
    def programmedTaskAction(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._programmedTaskAction = value
                self.update_update_informations()
            else:
                raise TypeError("programmedTaskAction must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def programmedTaskActionParameters(self):
        # always a copy: a value which can not be saved could be added in the dict without check
        return copy.deepcopy(self._programmedTaskActionParameters)

    @programmedTaskActionParameters.setter
    def programmedTaskActionParameters(self, value):
        if self.readOnly == False:
            if self.check_parameters_conformity(value):
                self._programmedTaskActionParameters = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("programmedTaskActionParameters must be dict with only values which can be saved in json")
        else:
            raise PermissionError("readOnly class")

    @property
    def programmedTaskIsCaughtUp(self):
        return self._programmedTaskIsCaughtUp

    @programmedTaskIsCaughtUp.setter
    def programmedTaskIsCaughtUp(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._programmedTaskIsCaughtUp = value
                self.update_update_informations()
            else:
                raise TypeError("programmedTaskIsCaughtUp must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def programmedTaskState(self):
        return self._programmedTaskState

    @programmedTaskState.setter
    def programmedTaskState(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def programmedTaskExecutionsCount(self):
        return self._programmedTaskExecutionsCount

    @programmedTaskExecutionsCount.setter
    def programmedTaskExecutionsCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def programmedTaskLastErrorName(self):
        return self._programmedTaskLastErrorName

    @programmedTaskLastErrorName.setter
    def programmedTaskLastErrorName(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def programmedTaskLastExecutionDatetime(self):
        return self._programmedTaskLastExecutionDatetime

    @programmedTaskLastExecutionDatetime.setter
    def programmedTaskLastExecutionDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def programmedTaskLastExecutionDatetimeIsoFormat(self):
        return self.get_iso_format(self.programmedTaskLastExecutionDatetime)

    @programmedTaskLastExecutionDatetimeIsoFormat.setter
    def programmedTaskLastExecutionDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def strProgrammedTaskLastExecutionDatetime(self):
        strDatetime = ""

        if self.programmedTaskLastExecutionDatetime is not None:
            strDatetime = self.get_str_datetime(self.programmedTaskLastExecutionDatetime)

        return strDatetime

    @strProgrammedTaskLastExecutionDatetime.setter
    def strProgrammedTaskLastExecutionDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def programmedTaskNextExecutionDatetime(self):
        return self._programmedTaskNextExecutionDatetime

    @programmedTaskNextExecutionDatetime.setter
    def programmedTaskNextExecutionDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def programmedTaskNextExecutionDatetimeIsoFormat(self):
        return self.get_iso_format(self.programmedTaskNextExecutionDatetime)

    @programmedTaskNextExecutionDatetimeIsoFormat.setter
    def programmedTaskNextExecutionDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def strProgrammedTaskNextExecutionDatetime(self):
        strDatetime = ""

        if self.programmedTaskNextExecutionDatetime is not None:
            strDatetime = self.get_str_datetime(self.programmedTaskNextExecutionDatetime)

        return strDatetime

    @strProgrammedTaskNextExecutionDatetime.setter
    def strProgrammedTaskNextExecutionDatetime(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_programmedTaskName_conformity(self):
        """
            method used for check the programmedTaskName attribute conformity

                return:
                    bool
        """
        programmedTaskNameIsConform = False

        if self.programmedTaskName == "" or self.check_name_conformity(self.programmedTaskName):
            programmedTaskNameIsConform = True

        return programmedTaskNameIsConform

    def check_programmedTaskAction_conformity(self):
        """
            method used for check the programmedTaskAction attribute conformity

                return:
                    bool
        """
        programmedTaskActionIsConform = False

        if self.programmedTaskAction == "" or self.check_name_conformity(self.programmedTaskAction):
            programmedTaskActionIsConform = True

        return programmedTaskActionIsConform

    def check_programmedTaskActionParameters_conformity(self):
        """
            method used for check the programmedTaskActionParameters attribute conformity

                return:
                    bool
        """
        programmedTaskActionParametersIsConform = False

        if self.check_parameters_conformity(self._programmedTaskActionParameters):
            programmedTaskActionParametersIsConform = True

        return programmedTaskActionParametersIsConform

    def check_programmedTaskIsCaughtUp_conformity(self):
        """
            method used for check the programmedTaskIsCaughtUp attribute conformity

                return:
                    bool
        """
        programmedTaskIsCaughtUpIsConform = False

        if self.check_attribute_type_conformity(self.programmedTaskIsCaughtUp, bool):
            programmedTaskIsCaughtUpIsConform = True

        return programmedTaskIsCaughtUpIsConform

    def check_execution_informations_conformity(self):
        """
            method used for check the conformity of the informations of the executions: state, count, last error, last and next datetimes

                return:
                    bool
        """
        informationsAreConform = False

        if self.programmedTaskState in PROGRAMMED_TASK_STATES:
            # python accepts True as the number 1: it is refused here
            if self.check_attribute_type_conformity(self.programmedTaskExecutionsCount, int) and self.check_attribute_type_conformity(self.programmedTaskExecutionsCount, bool) == False and self.programmedTaskExecutionsCount >= 0:
                if self.programmedTaskLastErrorName == "" or self.check_name_conformity(self.programmedTaskLastErrorName):
                    if self.programmedTaskLastExecutionDatetime is None or self.check_attribute_type_conformity(self.programmedTaskLastExecutionDatetime, datetime):
                        if self.programmedTaskNextExecutionDatetime is None or self.check_attribute_type_conformity(self.programmedTaskNextExecutionDatetime, datetime):
                            informationsAreConform = True

        return informationsAreConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_programmedTaskName_conformity()
                    and self.check_programmedTaskAction_conformity()
                    and self.check_programmedTaskActionParameters_conformity()
                    and self.check_programmedTaskIsCaughtUp_conformity()
                    and self.check_execution_informations_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """planning methods"""
    def get_next_execution_datetime(self, afterDatetime: datetime):
        """
            method used for calculate the next execution, always after afterDatetime
            (written by each daughter: the mother has no planning, it is never executed)

                return:
                    datetime (None: no more execution)
        """
        return None

    def is_missed(self, currentDatetime: datetime = None):
        """
            method used for know if the next execution is too late: the computer was off, or the program was stopped, at the planned hour
            (always False if programmedTaskIsCaughtUp is True: the execution is done late)
            (currentDatetime: None for the current datetime)

                return:
                    bool
        """
        isMissed = False
        currentDatetime = self.get_current_datetime(currentDatetime)

        if self.isActive and self.programmedTaskIsCaughtUp == False and self.programmedTaskNextExecutionDatetime is not None:
            if currentDatetime - self.programmedTaskNextExecutionDatetime > timedelta(seconds=PROGRAMMED_TASK_MAXIMUM_DELAY):
                isMissed = True

        return isMissed

    def is_due(self, currentDatetime: datetime = None):
        """
            method used for know if the task must be executed now
            (currentDatetime: None for the current datetime)

                return:
                    bool
        """
        isDue = False
        currentDatetime = self.get_current_datetime(currentDatetime)

        # an execution in progress is never doubled
        if self.isActive and self.isExpired == False and self.programmedTaskState != PROGRAMMED_TASK_RUNNING:
            if self.programmedTaskNextExecutionDatetime is not None:
                if self.programmedTaskNextExecutionDatetime <= currentDatetime and self.is_missed(currentDatetime) == False:
                    isDue = True

        return isDue

    """execution methods"""
    def start_execution(self, currentDatetime: datetime = None):
        """
            method used for tell that the action is launched: the state becomes running, and the next execution is planned
            (it does not look at the planned hour: a user can also launch a task by hand)
            (currentDatetime: None for the current datetime)

                return:
                    bool (False if the task is locked, disabled, or already in progress)
        """
        success = False

        if self.readOnly == False and self.isActive and self.programmedTaskState != PROGRAMMED_TASK_RUNNING:
            currentDatetime = self.get_current_datetime(currentDatetime)

            self._programmedTaskState = PROGRAMMED_TASK_RUNNING
            self._programmedTaskExecutionsCount = self._programmedTaskExecutionsCount + 1
            self._programmedTaskLastErrorName = ""
            self._programmedTaskLastExecutionDatetime = currentDatetime
            self.update_next_execution_datetime(currentDatetime)
            self.update_update_informations()
            success = True

        return success

    def end_execution(self, errorName: str = ""):
        """
            method used for tell that the action is ended
            (errorName: name of the class of the error, "" if the action has succeeded, never the message of the error: it can contain a secret)

                return:
                    bool (False if the task is locked, not in progress, or if the name is not usable)
        """
        success = False

        if self.readOnly == False and self.programmedTaskState == PROGRAMMED_TASK_RUNNING:
            if errorName == "" or self.check_name_conformity(errorName):
                self._programmedTaskLastErrorName = errorName

                if errorName != "":
                    self._programmedTaskState = PROGRAMMED_TASK_CRASHED
                elif self.programmedTaskNextExecutionDatetime is None:
                    self._programmedTaskState = PROGRAMMED_TASK_FINISHED
                else:
                    self._programmedTaskState = PROGRAMMED_TASK_WAITING

                self.update_update_informations()
                success = True

        return success

    def cancel_execution(self):
        """
            method used for forget an execution which will never end
            (example: a task saved during its action, then the computer was turned off: it is still running when it is loaded, without this method it would never be launched again)

                return:
                    bool (False if the task is locked or not in progress)
        """
        return self.end_execution()

    def skip_execution(self, currentDatetime: datetime = None):
        """
            method used for forget the planned execution and plan the next one (example: a missed execution)
            (currentDatetime: None for the current datetime)

                return:
                    bool (False if the task is locked, or if no execution is planned)
        """
        success = False

        if self.readOnly == False and self.programmedTaskNextExecutionDatetime is not None:
            # an execution planned in the future can be skipped too
            afterDatetime = max(self.get_current_datetime(currentDatetime), self.programmedTaskNextExecutionDatetime)

            self.update_next_execution_datetime(afterDatetime)
            self.update_update_informations()
            success = True

        return success

    """update methods"""
    def update_next_execution_datetime(self, afterDatetime: datetime = None):
        """
            method used by the class for plan the next execution, after afterDatetime (None: the current datetime)
            (a planning which crashes, in a mod, must not stop the program: the task has only no more execution)
        """
        try:
            # get_utc_datetime: a mod can give a local datetime (None if it is not a datetime)
            self._programmedTaskNextExecutionDatetime = self.get_utc_datetime(self.get_next_execution_datetime(self.get_current_datetime(afterDatetime)))
        except Exception as error:
            self._programmedTaskNextExecutionDatetime = None

        # running and crashed do not change here: they tell what happened to the last execution
        if self._programmedTaskNextExecutionDatetime is None and self._programmedTaskState == PROGRAMMED_TASK_WAITING:
            self._programmedTaskState = PROGRAMMED_TASK_FINISHED
        elif self._programmedTaskNextExecutionDatetime is not None and self._programmedTaskState == PROGRAMMED_TASK_FINISHED:
            self._programmedTaskState = PROGRAMMED_TASK_WAITING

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
                    if key == "programmedTaskName":
                        self.programmedTaskName = updateData[key]
                        success = True

                    elif key == "programmedTaskAction":
                        self.programmedTaskAction = updateData[key]
                        success = True

                    elif key == "programmedTaskActionParameters":
                        self.programmedTaskActionParameters = updateData[key]
                        success = True

                    elif key == "programmedTaskIsCaughtUp":
                        self.programmedTaskIsCaughtUp = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """restore methods"""
    def restore_informations(self, data: dict):
        """
            method used for restore the saved informations of the class, called by __init_from_dict__ after the creation of the class

                return:
                    bool
        """
        return self.restore_execution_informations(data)

    def restore_execution_informations(self, data: dict):
        """
            method used for restore the informations of the executions from a dict: a loaded task still knows its last and its next executions
            (the next execution is not calculated again: it is how the program knows that an execution was missed while it was stopped)

                return:
                    bool (an exception is raised if a data is bad)
        """
        lastExecutionDatetime = None
        nextExecutionDatetime = None

        # "": there is no datetime
        if data["programmedTaskLastExecutionDatetimeIsoFormat"] != "":
            lastExecutionDatetime = self.get_utc_datetime_from_iso_format(data["programmedTaskLastExecutionDatetimeIsoFormat"])

        if data["programmedTaskNextExecutionDatetimeIsoFormat"] != "":
            nextExecutionDatetime = self.get_utc_datetime_from_iso_format(data["programmedTaskNextExecutionDatetimeIsoFormat"])

        self._programmedTaskState = data["programmedTaskState"]
        self._programmedTaskExecutionsCount = data["programmedTaskExecutionsCount"]
        self._programmedTaskLastErrorName = data["programmedTaskLastErrorName"]
        self._programmedTaskLastExecutionDatetime = lastExecutionDatetime
        self._programmedTaskNextExecutionDatetime = nextExecutionDatetime

        if self.check_execution_informations_conformity() == False:
            raise TypeError("the informations of the executions are not conform")

        return True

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
                    'programmedTaskName': self.programmedTaskName,
                    'programmedTaskAction': self.programmedTaskAction,
                    'programmedTaskActionParameters': self.programmedTaskActionParameters,
                    'programmedTaskIsCaughtUp': self.programmedTaskIsCaughtUp,
                    'programmedTaskState': self.programmedTaskState,
                    'programmedTaskExecutionsCount': self.programmedTaskExecutionsCount,
                    'programmedTaskLastErrorName': self.programmedTaskLastErrorName,
                    'programmedTaskLastExecutionDatetimeIsoFormat': self.programmedTaskLastExecutionDatetimeIsoFormat,
                    'programmedTaskNextExecutionDatetimeIsoFormat': self.programmedTaskNextExecutionDatetimeIsoFormat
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
                    self.programmedTaskName = data['programmedTaskName']
                    self.programmedTaskAction = data['programmedTaskAction']
                    self.programmedTaskActionParameters = data['programmedTaskActionParameters']
                    self.programmedTaskIsCaughtUp = data['programmedTaskIsCaughtUp']

                    if MainClass.from_dict(self, data):
                        # after all the attributes: some of them plan again the next execution
                        self.restore_execution_informations(data)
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
                programmedTaskName: {self.programmedTaskName}\n\
                programmedTaskAction: {self.programmedTaskAction}\n\
                programmedTaskActionParameters: {self.programmedTaskActionParameters}\n\
                programmedTaskIsCaughtUp: {self.programmedTaskIsCaughtUp}\n\
                programmedTaskState: {self.programmedTaskState}\n\
                programmedTaskExecutionsCount: {self.programmedTaskExecutionsCount}\n\
                programmedTaskLastErrorName: {self.programmedTaskLastErrorName}\n\
                programmedTaskLastExecutionDatetimeIsoFormat: {self.programmedTaskLastExecutionDatetimeIsoFormat}\n\
                programmedTaskNextExecutionDatetimeIsoFormat: {self.programmedTaskNextExecutionDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT