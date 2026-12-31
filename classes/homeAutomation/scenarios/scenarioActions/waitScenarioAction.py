"""core imports"""
from globalValues import MAX_SCENARIO_WAIT_DURATION
from classes.homeAutomation.scenarios.scenarioActions.scenarioAction import *

"""basic values"""
BASIC_DESCRIPTION = "instance of wait scenario action"
BASIC_CLASS_DESCRIPTION = "class which describes a wait between two actions of a scenario"

class WaitScenarioAction(ScenarioAction):
    """
        class which describes a wait between two actions of a scenario

            the wait ends immediately if the scenario is stopped

            example, wait 2 minutes:
                action = WaitScenarioAction(waitScenarioActionDuration=120, readOnly=False)

            heritage:
                MainClass
                ScenarioAction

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

                scenarioActionName: str

                waitScenarioActionDuration: float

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

                scenario action informations:
                    scenarioActionName: name of the action, chosen by the user, "" if it is unknown (str)

                wait informations:
                    waitScenarioActionDuration: duration of the wait, in seconds (float, 1 day maximum)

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
                    check_duration_conformity: method used for check if a value can be the duration of a wait (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: WaitScenarioAction)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: WaitScenarioAction)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: WaitScenarioAction)

                check methods:
                    check_waitScenarioActionDuration_conformity: method used for check the conformity of the waitScenarioActionDuration attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                execution methods:
                    execute: method used for wait (return: list(dict) (always []: a stopped wait is not a failure))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, waitScenarioActionDuration: float = 1.0, scenarioActionName: str = "", id: int = 0, readOnly: bool = True, classType: str = "WaitScenarioAction", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "WaitScenarioAction", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ScenarioAction.__init__(self,
                                    scenarioActionName=scenarioActionName,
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

            if self.check_duration_conformity(waitScenarioActionDuration):
                self._waitScenarioActionDuration = float(waitScenarioActionDuration)
            else:
                raise TypeError("waitScenarioActionDuration must be a number of seconds bigger than 0, 1 day maximum")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_duration_conformity(duration):
        """
            method used for check if a value can be the duration of a wait: a number of seconds bigger than 0, 1 day maximum
            (python accepts True as the number 1: it is refused here)

                return:
                    bool
        """
        durationIsConform = False

        if MainClass.check_attribute_type_conformity(duration, (int, float)) and MainClass.check_attribute_type_conformity(duration, bool) == False:
            if 0 < duration <= MAX_SCENARIO_WAIT_DURATION:
                durationIsConform = True

        return durationIsConform

    ###Properties###
    @property
    def waitScenarioActionDuration(self):
        return self._waitScenarioActionDuration

    @waitScenarioActionDuration.setter
    def waitScenarioActionDuration(self, value):
        if self.readOnly == False:
            if self.check_duration_conformity(value):
                self._waitScenarioActionDuration = float(value)
                self.update_update_informations()
            else:
                raise TypeError("waitScenarioActionDuration must be a number of seconds bigger than 0, 1 day maximum")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_waitScenarioActionDuration_conformity(self):
        """
            method used for check the waitScenarioActionDuration attribute conformity

                return:
                    bool
        """
        waitScenarioActionDurationIsConform = False

        if self.check_duration_conformity(self.waitScenarioActionDuration):
            waitScenarioActionDurationIsConform = True

        return waitScenarioActionDurationIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ScenarioAction.check_attributes_conformity(self):
            if self.check_waitScenarioActionDuration_conformity():
                attributesAreConform = True

        return attributesAreConform

    """execution methods"""
    def execute(self, scenario, deviceManager):
        """
            method used for wait, until the end of the duration or until the stop of the scenario

                return:
                    list(dict) (always []: a stopped wait is not a failure)
        """
        scenario.wait(self.waitScenarioActionDuration)

        return []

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
                    if key == "waitScenarioActionDuration":
                        self.waitScenarioActionDuration = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ScenarioAction.update(self, updateData):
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
            superData = ScenarioAction.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'waitScenarioActionDuration': self.waitScenarioActionDuration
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
                    self.waitScenarioActionDuration = data['waitScenarioActionDuration']

                    if ScenarioAction.from_dict(self, data):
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
            return (f"{ScenarioAction.__str__(self)}\
                waitScenarioActionDuration: {self.waitScenarioActionDuration}\n")
        else:
            return NOT_CONFORM_TEXT