"""core imports"""
from globalValues import MAX_SCENARIO_NAME_LENGTH
from globalValues import SCENARIO_FAILURE_ACTION_UNKNOWN
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of scenario action"
BASIC_CLASS_DESCRIPTION = "class mother of all the actions of the scenarios"

class ScenarioAction(MainClass):
    """
        class mother of all the actions of the scenarios: one thing to do (turn on a light, wait...)

            the action only knows what to do, its scenario calls execute at the right moment

            daughters, one by kind of action:
                DeviceScenarioAction: gives an order to a device, to a place or to the domicile
                WaitScenarioAction: waits before the next action
                LaunchScenarioAction: launches another scenario

            a daughter only writes execute, all the rest is written here
            a daughter with its own attributes also writes its own to_dict and from_dict, like DeviceScenarioAction

            example of mod, a new action (the text is kept in extraData: no attribute to add):
                class SayScenarioAction(ScenarioAction):
                    def execute(self, scenario, programManagers):
                        speaker.say(self.extraData.get("text", ""))
                        return []

                scenario.add_action(SayScenarioAction(scenarioActionName="good night", extraData={"text": "good night"}, readOnly=False))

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

                scenarioActionName: str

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
                    check_name_conformity: method used for check if a value can be the name of an action, or the reason of a failure (return: bool)
                    check_failures_conformity: method used for check if a value can be the answer of execute (return: bool)
                    create_failure: method used by execute for describe a failure (return: dict)
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ScenarioAction)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ScenarioAction)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ScenarioAction)

                check methods:
                    check_scenarioActionName_conformity: method used for check the conformity of the scenarioActionName attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                rights methods:
                    get_needed_rights: method used for get the rights that a user needs for write or launch this action by hand (return: list(str))
                    get_launched_scenarios_ids: method used for get the scenarios launched by the action: their rights are needed too (return: list(str))

                execution methods:
                    execute: method written by each daughter, do the action (return: list(dict) ([] if everything has succeeded))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (an action which is disabled, isActive, is ignored by its scenario)
    """

    def __init__(self, scenarioActionName: str = "", id: int = 0, readOnly: bool = True, classType: str = "ScenarioAction", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ScenarioAction", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if scenarioActionName == "" or self.check_name_conformity(scenarioActionName):
                self._scenarioActionName = scenarioActionName
            else:
                raise TypeError("scenarioActionName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of an action, or the reason of a failure: a text of 1 to 100 visible characters
            (these texts are written in the logs: a line break would allow to write a false line)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if 0 < len(name) <= MAX_SCENARIO_NAME_LENGTH and name.isprintable() and name.strip() == name:
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_failures_conformity(failures):
        """
            method used for check if a value can be the answer of execute: a list of failures created by create_failure

                return:
                    bool
        """
        failuresAreConform = False

        if MainClass.check_attribute_type_conformity(failures, list):
            failuresAreConform = True

            # only one bad failure is enough for refuse the list
            for failure in failures:
                if (MainClass.check_attribute_type_conformity(failure, dict) == False
                        or set(failure.keys()) != {"targetUuid", "reason"}
                        or MainClass.check_attribute_type_conformity(failure["targetUuid"], str) == False
                        or ScenarioAction.check_name_conformity(failure["reason"]) == False):
                    failuresAreConform = False
                    break

        return failuresAreConform

    @staticmethod
    def create_failure(reason: str, targetUuid: str = ""):
        """
            method used by execute for describe a failure
                - reason: short text, see the scenario values of globalValues. Never a private value: it is saved and written in the logs
                - targetUuid: uuid of the concerned element (device, scenario...), "" if there is none

                example:
                    {"targetUuid": "...", "reason": "deviceNotReachable"}

                return:
                    dict
        """
        return {"targetUuid": targetUuid, "reason": reason}

    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event
            (written again by a daughter or a mod which has a private information)

                return:
                    list(str)
        """
        return []

    ###Properties###
    @property
    def scenarioActionName(self):
        return self._scenarioActionName

    @scenarioActionName.setter
    def scenarioActionName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._scenarioActionName = value
                self.update_update_informations()
            else:
                raise TypeError("scenarioActionName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_scenarioActionName_conformity(self):
        """
            method used for check the scenarioActionName attribute conformity

                return:
                    bool
        """
        scenarioActionNameIsConform = False

        if self.scenarioActionName == "" or self.check_name_conformity(self.scenarioActionName):
            scenarioActionNameIsConform = True

        return scenarioActionNameIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if self.check_scenarioActionName_conformity():
                attributesAreConform = True

        return attributesAreConform

    """rights methods"""
    def get_needed_rights(self, programManagers: dict):
        """
            method used for get the rights that a user needs for write this action in a scenario, or for launch it by hand
            (written again by a daughter or a mod whose action needs a right. A scenario launched by its trigger checks nothing)

                return:
                    list(str) (see USER_RIGHTS in globalValues, [] if no right is needed)
        """
        return []

    def get_launched_scenarios_ids(self):
        """
            method used for get the scenarios launched by the action: their rights are needed too

                return:
                    list(str) (uuids)
        """
        return []

    """execution methods"""
    def execute(self, scenario, programManagers):
        """
            method used for do the action, written by each daughter
                - scenario: Scenario in progress, it gives wait, is_stop_asked and get_known_scenario
                - programManagers: managers of the program, see add_program_manager of ScenarioManager (dict ({name: manager}, {}: there is none))
            (the mother does nothing: it takes the place of an action whose mod is disabled, the user must know that it was not done)

                return:
                    list(dict) ([] if everything has succeeded, see create_failure)
        """
        return [self.create_failure(SCENARIO_FAILURE_ACTION_UNKNOWN)]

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
                    if key == "scenarioActionName":
                        self.scenarioActionName = updateData[key]
                        success = True

                    else:
                        pass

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
                    'scenarioActionName': self.scenarioActionName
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
                    self.scenarioActionName = data['scenarioActionName']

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
                scenarioActionName: {self.scenarioActionName}\n")
        else:
            return NOT_CONFORM_TEXT