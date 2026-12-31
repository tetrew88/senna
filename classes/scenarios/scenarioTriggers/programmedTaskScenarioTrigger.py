"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskOperationEvents.programmedTaskExecuted import ProgrammedTaskExecuted
from classes.scenarios.scenarioTriggers.scenarioTrigger import *

"""basic values"""
BASIC_DESCRIPTION = "instance of programmed task scenario trigger"
BASIC_CLASS_DESCRIPTION = "class which describes a trigger of a scenario which waits for a programmed task"

class ProgrammedTaskScenarioTrigger(ScenarioTrigger):
    """
        class which describes a trigger of a scenario: a programmed task is executed (every day at 7:00, every 10 minutes...)

            the events of the ProgrammedTaskManager must be given to the ScenarioManager, see treat_event

            example:
                trigger = ProgrammedTaskScenarioTrigger(programmedTaskScenarioTriggerTaskName="every morning", readOnly=False)

            heritage:
                MainClass
                ScenarioTrigger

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

                scenarioTriggerName: str

                programmedTaskScenarioTriggerTaskName: str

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

                scenario trigger informations:
                    scenarioTriggerName: name of the trigger, chosen by the user, "" if it is unknown (str)

                programmed task informations:
                    programmedTaskScenarioTriggerTaskName: name of the programmed task, "" if it is not chosen (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ProgrammedTaskScenarioTrigger)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ProgrammedTaskScenarioTrigger)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ProgrammedTaskScenarioTrigger)

                check methods:
                    check_programmedTaskScenarioTriggerTaskName_conformity: method used for check the conformity of the programmedTaskScenarioTriggerTaskName attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                trigger methods:
                    is_triggered: method used for know if the event is the execution of the programmed task (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, programmedTaskScenarioTriggerTaskName: str = "", scenarioTriggerName: str = "", id: int = 0, readOnly: bool = True, classType: str = "ProgrammedTaskScenarioTrigger", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ProgrammedTaskScenarioTrigger", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ScenarioTrigger.__init__(self,
                                     scenarioTriggerName=scenarioTriggerName,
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

            if programmedTaskScenarioTriggerTaskName == "" or self.check_name_conformity(programmedTaskScenarioTriggerTaskName):
                self._programmedTaskScenarioTriggerTaskName = programmedTaskScenarioTriggerTaskName
            else:
                raise TypeError("programmedTaskScenarioTriggerTaskName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def programmedTaskScenarioTriggerTaskName(self):
        return self._programmedTaskScenarioTriggerTaskName

    @programmedTaskScenarioTriggerTaskName.setter
    def programmedTaskScenarioTriggerTaskName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._programmedTaskScenarioTriggerTaskName = value
                self.update_update_informations()
            else:
                raise TypeError("programmedTaskScenarioTriggerTaskName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_programmedTaskScenarioTriggerTaskName_conformity(self):
        """
            method used for check the programmedTaskScenarioTriggerTaskName attribute conformity

                return:
                    bool
        """
        programmedTaskScenarioTriggerTaskNameIsConform = False

        if self.programmedTaskScenarioTriggerTaskName == "" or self.check_name_conformity(self.programmedTaskScenarioTriggerTaskName):
            programmedTaskScenarioTriggerTaskNameIsConform = True

        return programmedTaskScenarioTriggerTaskNameIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ScenarioTrigger.check_attributes_conformity(self):
            if self.check_programmedTaskScenarioTriggerTaskName_conformity():
                attributesAreConform = True

        return attributesAreConform

    """trigger methods"""
    def is_triggered(self, event, programManagers):
        """
            method used for know if the event is the execution of the programmed task

                return:
                    bool
        """
        triggered = False

        if self.programmedTaskScenarioTriggerTaskName != "" and isinstance(event, ProgrammedTaskExecuted):
            triggered = event.targetProgrammedTaskName == self.programmedTaskScenarioTriggerTaskName

        return triggered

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
                    if key == "programmedTaskScenarioTriggerTaskName":
                        self.programmedTaskScenarioTriggerTaskName = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ScenarioTrigger.update(self, updateData):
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
            superData = ScenarioTrigger.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'programmedTaskScenarioTriggerTaskName': self.programmedTaskScenarioTriggerTaskName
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
                    self.programmedTaskScenarioTriggerTaskName = data['programmedTaskScenarioTriggerTaskName']

                    if ScenarioTrigger.from_dict(self, data):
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
            return (f"{ScenarioTrigger.__str__(self)}\
                programmedTaskScenarioTriggerTaskName: {self.programmedTaskScenarioTriggerTaskName}\n")
        else:
            return NOT_CONFORM_TEXT