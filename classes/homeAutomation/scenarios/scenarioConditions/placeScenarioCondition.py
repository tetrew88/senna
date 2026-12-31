"""core imports"""
from globalValues import HOME_AUTOMATION_DEVICE_MANAGER
from globalValues import MEASURE_SENSOR_TEMPERATURE
from globalValues import SCENARIO_COMPARISON_LOWER
from globalValues import SCENARIO_CONDITION_COMPARISONS
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from classes.scenarios.scenarioConditions.scenarioCondition import *
from classes.tools.scenarioTools.scenarioTool import ScenarioTool

"""basic values"""
BASIC_DESCRIPTION = "instance of place scenario condition"
BASIC_CLASS_DESCRIPTION = "class which describes a condition of a scenario which looks at the sensors of a place"

class PlaceScenarioCondition(ScenarioCondition):
    """
        class which describes a condition of a scenario on a place: only if the living room is colder than 19, only if its window is closed...

            the value is the one of the place, calculated now from all its sensors (see PlaceTool)
            an unknown value (no sensor, or no sensor which answers) refuses the launch

            example, only if the window of the living room is closed:
                condition = PlaceScenarioCondition(placeScenarioConditionPlaceId=livingRoom.placeId, placeScenarioConditionValueType=BINARY_SENSOR_WINDOW, placeScenarioConditionComparison="equal", placeScenarioConditionValueContent=False, readOnly=False)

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

                placeScenarioConditionPlaceId: str
                placeScenarioConditionValueType: str
                placeScenarioConditionComparison: str
                placeScenarioConditionValueContent: any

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

                place informations:
                    placeScenarioConditionPlaceId: id of the room or of the exterior, "" if it is not chosen (str)
                    placeScenarioConditionValueType: what is watched: a type of measure or of detection, see MEASURE_SENSOR_TYPES and BINARY_SENSOR_TYPES (str, example: "temperature", "humidity", "motion")
                    placeScenarioConditionComparison: comparison between the value of the place and the awaited one (str: equal, different, lower, higher)
                    placeScenarioConditionValueContent: awaited value (int or float for a measure, bool for a detection)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PlaceScenarioCondition)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PlaceScenarioCondition)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PlaceScenarioCondition)

                check methods:
                    check_placeScenarioConditionPlaceId_conformity: method used for check the conformity of the placeScenarioConditionPlaceId attribute (return: bool)
                    check_placeScenarioConditionValueType_conformity: method used for check the conformity of the placeScenarioConditionValueType attribute (return: bool)
                    check_placeScenarioConditionComparison_conformity: method used for check the conformity of the placeScenarioConditionComparison attribute (return: bool)
                    check_placeScenarioConditionValueContent_conformity: method used for check the conformity of the placeScenarioConditionValueContent attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                condition methods:
                    is_fulfilled: method used for know if the place has the awaited value now (return: bool)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, placeScenarioConditionPlaceId: str = "", placeScenarioConditionValueType: str = MEASURE_SENSOR_TEMPERATURE, placeScenarioConditionComparison: str = SCENARIO_COMPARISON_LOWER, placeScenarioConditionValueContent = 0, scenarioConditionName: str = "", id: int = 0, readOnly: bool = True, classType: str = "PlaceScenarioCondition", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PlaceScenarioCondition", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if placeScenarioConditionPlaceId == "" or self.check_name_conformity(placeScenarioConditionPlaceId):
                if self.check_name_conformity(placeScenarioConditionValueType):
                    if placeScenarioConditionComparison in SCENARIO_CONDITION_COMPARISONS:
                        if HomeAutomationDeviceValue.check_value_type_conformity(placeScenarioConditionValueContent):
                            self._placeScenarioConditionPlaceId = placeScenarioConditionPlaceId
                            self._placeScenarioConditionValueType = placeScenarioConditionValueType
                            self._placeScenarioConditionComparison = placeScenarioConditionComparison
                            self._placeScenarioConditionValueContent = placeScenarioConditionValueContent
                        else:
                            raise TypeError("placeScenarioConditionValueContent must be a bool, a number or a short text")
                    else:
                        raise TypeError("placeScenarioConditionComparison must be equal, different, lower or higher")
                else:
                    raise TypeError("placeScenarioConditionValueType must be a short text without invisible character")
            else:
                raise TypeError("placeScenarioConditionPlaceId must be a short text without invisible character")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def placeScenarioConditionPlaceId(self):
        return self._placeScenarioConditionPlaceId

    @placeScenarioConditionPlaceId.setter
    def placeScenarioConditionPlaceId(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._placeScenarioConditionPlaceId = value
                self.update_update_informations()
            else:
                raise TypeError("placeScenarioConditionPlaceId must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeScenarioConditionValueType(self):
        return self._placeScenarioConditionValueType

    @placeScenarioConditionValueType.setter
    def placeScenarioConditionValueType(self, value):
        if self.readOnly == False:
            if self.check_name_conformity(value):
                self._placeScenarioConditionValueType = value
                self.update_update_informations()
            else:
                raise TypeError("placeScenarioConditionValueType must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeScenarioConditionComparison(self):
        return self._placeScenarioConditionComparison

    @placeScenarioConditionComparison.setter
    def placeScenarioConditionComparison(self, value):
        if self.readOnly == False:
            if value in SCENARIO_CONDITION_COMPARISONS:
                self._placeScenarioConditionComparison = value
                self.update_update_informations()
            else:
                raise TypeError("placeScenarioConditionComparison must be equal, different, lower or higher")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeScenarioConditionValueContent(self):
        return self._placeScenarioConditionValueContent

    @placeScenarioConditionValueContent.setter
    def placeScenarioConditionValueContent(self, value):
        if self.readOnly == False:
            if HomeAutomationDeviceValue.check_value_type_conformity(value):
                self._placeScenarioConditionValueContent = value
                self.update_update_informations()
            else:
                raise TypeError("placeScenarioConditionValueContent must be a bool, a number or a short text")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_placeScenarioConditionPlaceId_conformity(self):
        """
            method used for check the placeScenarioConditionPlaceId attribute conformity

                return:
                    bool
        """
        placeScenarioConditionPlaceIdIsConform = False

        if self.placeScenarioConditionPlaceId == "" or self.check_name_conformity(self.placeScenarioConditionPlaceId):
            placeScenarioConditionPlaceIdIsConform = True

        return placeScenarioConditionPlaceIdIsConform

    def check_placeScenarioConditionValueType_conformity(self):
        """
            method used for check the placeScenarioConditionValueType attribute conformity

                return:
                    bool
        """
        placeScenarioConditionValueTypeIsConform = False

        if self.check_name_conformity(self.placeScenarioConditionValueType):
            placeScenarioConditionValueTypeIsConform = True

        return placeScenarioConditionValueTypeIsConform

    def check_placeScenarioConditionComparison_conformity(self):
        """
            method used for check the placeScenarioConditionComparison attribute conformity

                return:
                    bool
        """
        placeScenarioConditionComparisonIsConform = False

        if self.placeScenarioConditionComparison in SCENARIO_CONDITION_COMPARISONS:
            placeScenarioConditionComparisonIsConform = True

        return placeScenarioConditionComparisonIsConform

    def check_placeScenarioConditionValueContent_conformity(self):
        """
            method used for check the placeScenarioConditionValueContent attribute conformity

                return:
                    bool
        """
        placeScenarioConditionValueContentIsConform = False

        if HomeAutomationDeviceValue.check_value_type_conformity(self.placeScenarioConditionValueContent):
            placeScenarioConditionValueContentIsConform = True

        return placeScenarioConditionValueContentIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ScenarioCondition.check_attributes_conformity(self):
            if (self.check_placeScenarioConditionPlaceId_conformity()
                    and self.check_placeScenarioConditionValueType_conformity()
                    and self.check_placeScenarioConditionComparison_conformity()
                    and self.check_placeScenarioConditionValueContent_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """condition methods"""
    def is_fulfilled(self, scenario, programManagers):
        """
            method used for know if the place has the awaited value now

                return:
                    bool (False if the value is unknown)
        """
        deviceManager = programManagers.get(HOME_AUTOMATION_DEVICE_MANAGER)
        conditionIsFulfilled = False

        if deviceManager is not None and self.placeScenarioConditionPlaceId != "":
            content = deviceManager.get_place_measure(self.placeScenarioConditionPlaceId, self.placeScenarioConditionValueType)

            # not a measure: a detection
            if content is None:
                content = deviceManager.get_place_detection(self.placeScenarioConditionPlaceId, self.placeScenarioConditionValueType)

            conditionIsFulfilled = ScenarioTool.compare_contents(content, self.placeScenarioConditionComparison, self.placeScenarioConditionValueContent)

        return conditionIsFulfilled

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
                    if key == "placeScenarioConditionPlaceId":
                        self.placeScenarioConditionPlaceId = updateData[key]
                        success = True

                    elif key == "placeScenarioConditionValueType":
                        self.placeScenarioConditionValueType = updateData[key]
                        success = True

                    elif key == "placeScenarioConditionComparison":
                        self.placeScenarioConditionComparison = updateData[key]
                        success = True

                    elif key == "placeScenarioConditionValueContent":
                        self.placeScenarioConditionValueContent = updateData[key]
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
                    'placeScenarioConditionPlaceId': self.placeScenarioConditionPlaceId,
                    'placeScenarioConditionValueType': self.placeScenarioConditionValueType,
                    'placeScenarioConditionComparison': self.placeScenarioConditionComparison,
                    'placeScenarioConditionValueContent': self.placeScenarioConditionValueContent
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
                    self.placeScenarioConditionPlaceId = data['placeScenarioConditionPlaceId']
                    self.placeScenarioConditionValueType = data['placeScenarioConditionValueType']
                    self.placeScenarioConditionComparison = data['placeScenarioConditionComparison']
                    self.placeScenarioConditionValueContent = data['placeScenarioConditionValueContent']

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
                placeScenarioConditionPlaceId: {self.placeScenarioConditionPlaceId}\n\
                placeScenarioConditionValueType: {self.placeScenarioConditionValueType}\n\
                placeScenarioConditionComparison: {self.placeScenarioConditionComparison}\n\
                placeScenarioConditionValueContent: {self.placeScenarioConditionValueContent}\n")
        else:
            return NOT_CONFORM_TEXT