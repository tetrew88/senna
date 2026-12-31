"""core imports"""
from classes.scenarios.scenarioActions.scenarioAction import ScenarioAction
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of scenario condition"
BASIC_CLASS_DESCRIPTION = "class mother of all the conditions of the scenarios"

class ScenarioCondition(MainClass):
    """
        class mother of all the conditions of the scenarios: what must be true when a trigger wants to launch a scenario (only at night, only if the door is closed...)

            a scenario with several conditions needs all of them
            a scenario launched by hand does not look at its conditions: the user decides

            daughters, one by kind of condition:
                TimeScenarioCondition: hours of the day and days of the week
                DeviceScenarioCondition: content of a device (lamp on, temperature...)
                PlaceScenarioCondition: temperature, humidity... or detection of a place

            a daughter only writes is_fulfilled, all the rest is written here

            example of mod, a new condition:
                class RainScenarioCondition(ScenarioCondition):
                    def is_fulfilled(self, scenario, programManagers):
                        return weather.is_raining()

                scenario.add_condition(RainScenarioCondition(scenarioConditionName="rain", readOnly=False))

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

                scenarioConditionName: str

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
                    check_name_conformity: method used for check if a value can be the name of a condition (return: bool)
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ScenarioCondition)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ScenarioCondition)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ScenarioCondition)

                check methods:
                    check_scenarioConditionName_conformity: method used for check the conformity of the scenarioConditionName attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                condition methods:
                    is_fulfilled: method written by each daughter, know if the scenario can be launched now (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (a condition which is disabled, isActive, is ignored by its scenario)
    """

    def __init__(self, scenarioConditionName: str = "", id: int = 0, readOnly: bool = True, classType: str = "ScenarioCondition", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ScenarioCondition", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if scenarioConditionName == "" or self.check_name_conformity(scenarioConditionName):
                self._scenarioConditionName = scenarioConditionName
            else:
                raise TypeError("scenarioConditionName must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a condition: same rule as the name of an action

                return:
                    bool
        """
        return ScenarioAction.check_name_conformity(name)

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
    def scenarioConditionName(self):
        return self._scenarioConditionName

    @scenarioConditionName.setter
    def scenarioConditionName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._scenarioConditionName = value
                self.update_update_informations()
            else:
                raise TypeError("scenarioConditionName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_scenarioConditionName_conformity(self):
        """
            method used for check the scenarioConditionName attribute conformity

                return:
                    bool
        """
        scenarioConditionNameIsConform = False

        if self.scenarioConditionName == "" or self.check_name_conformity(self.scenarioConditionName):
            scenarioConditionNameIsConform = True

        return scenarioConditionNameIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if self.check_scenarioConditionName_conformity():
                attributesAreConform = True

        return attributesAreConform

    """condition methods"""
    def is_fulfilled(self, scenario, programManagers):
        """
            method used for know if the scenario can be launched now, written by each daughter
                - scenario: Scenario which a trigger wants to launch
                - programManagers: managers of the program, see add_program_manager of ScenarioManager (dict ({name: manager}, {}: there is none))
            (the mother always refuses: it takes the place of a condition whose mod is disabled, a door must not open because a condition is unknown)

                return:
                    bool
        """
        return False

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
                    if key == "scenarioConditionName":
                        self.scenarioConditionName = updateData[key]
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
                    'scenarioConditionName': self.scenarioConditionName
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
                    self.scenarioConditionName = data['scenarioConditionName']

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
                scenarioConditionName: {self.scenarioConditionName}\n")
        else:
            return NOT_CONFORM_TEXT