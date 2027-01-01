"""core imports"""
from globalValues import SCENARIO_FAILURE_SCENARIO_FAILED
from globalValues import SCENARIO_FAILURE_SCENARIO_NOT_FOUND
from globalValues import SCENARIO_FAILURE_SCENARIO_NOT_LAUNCHED
from classes.scenarios.scenarioActions.scenarioAction import *

"""basic values"""
BASIC_DESCRIPTION = "instance of launch scenario action"
BASIC_CLASS_DESCRIPTION = "class which describes the launch of another scenario by a scenario"

class LaunchScenarioAction(ScenarioAction):
    """
        class which describes the launch of another scenario by a scenario

            the next action waits for the end of the launched scenario
            a scenario in progress can not be launched a second time: two scenarios which launch each other do not turn without end

            example:
                action = LaunchScenarioAction(launchScenarioActionScenarioId=goodNight.uuid, readOnly=False)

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

                launchScenarioActionScenarioId: str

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

                launch informations:
                    launchScenarioActionScenarioId: uuid of the scenario to launch, "" if it is not chosen (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: LaunchScenarioAction)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: LaunchScenarioAction)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: LaunchScenarioAction)

                check methods:
                    check_launchScenarioActionScenarioId_conformity: method used for check the conformity of the launchScenarioActionScenarioId attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                rights methods:
                    get_launched_scenarios_ids: method used for get the scenarios launched by the action: their rights are needed too (return: list(str))

                execution methods:
                    execute: method used for launch the other scenario and wait for its end (return: list(dict) ([] if it has succeeded))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, launchScenarioActionScenarioId: str = "", scenarioActionName: str = "", id: int = 0, readOnly: bool = True, classType: str = "LaunchScenarioAction", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "LaunchScenarioAction", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if launchScenarioActionScenarioId == "" or self.check_name_conformity(launchScenarioActionScenarioId):
                self._launchScenarioActionScenarioId = launchScenarioActionScenarioId
            else:
                raise TypeError("launchScenarioActionScenarioId must be a short text without invisible character")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def launchScenarioActionScenarioId(self):
        return self._launchScenarioActionScenarioId

    @launchScenarioActionScenarioId.setter
    def launchScenarioActionScenarioId(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._launchScenarioActionScenarioId = value
                self.update_update_informations()
            else:
                raise TypeError("launchScenarioActionScenarioId must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_launchScenarioActionScenarioId_conformity(self):
        """
            method used for check the launchScenarioActionScenarioId attribute conformity

                return:
                    bool
        """
        launchScenarioActionScenarioIdIsConform = False

        if self.launchScenarioActionScenarioId == "" or self.check_name_conformity(self.launchScenarioActionScenarioId):
            launchScenarioActionScenarioIdIsConform = True

        return launchScenarioActionScenarioIdIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ScenarioAction.check_attributes_conformity(self):
            if self.check_launchScenarioActionScenarioId_conformity():
                attributesAreConform = True

        return attributesAreConform

    """rights methods"""
    def get_launched_scenarios_ids(self):
        """
            method used for get the scenarios launched by the action: their rights are needed too

                return:
                    list(str) (uuids)
        """
        return [self.launchScenarioActionScenarioId]

    """execution methods"""
    def execute(self, scenario, programManagers):
        """
            method used for launch the other scenario and wait for its end
            (the details of its failures stay in its own scenarioLastFailures)

                return:
                    list(dict) ([] if it has succeeded, or if it was stopped)
        """
        failures = []
        launchedScenario = scenario.get_known_scenario(self.launchScenarioActionScenarioId)

        if launchedScenario is None:
            failures.append(self.create_failure(SCENARIO_FAILURE_SCENARIO_NOT_FOUND))

        elif launchedScenario.can_run() == False:
            failures.append(self.create_failure(SCENARIO_FAILURE_SCENARIO_NOT_LAUNCHED))

        # same stop: when the first scenario is stopped, the launched one is stopped too
        elif launchedScenario.run(programManagers, scenario.get_known_scenarios(), scenario.get_stop_event()) == False:
            if scenario.is_stop_asked() == False:
                failures.append(self.create_failure(SCENARIO_FAILURE_SCENARIO_FAILED))

        return failures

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
                    if key == "launchScenarioActionScenarioId":
                        self.launchScenarioActionScenarioId = updateData[key]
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
                    'launchScenarioActionScenarioId': self.launchScenarioActionScenarioId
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
                    self.launchScenarioActionScenarioId = data['launchScenarioActionScenarioId']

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
                launchScenarioActionScenarioId: {self.launchScenarioActionScenarioId}\n")
        else:
            return NOT_CONFORM_TEXT