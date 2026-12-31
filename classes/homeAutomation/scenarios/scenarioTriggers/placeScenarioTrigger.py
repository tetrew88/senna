"""core imports"""
from globalValues import MEASURE_SENSOR_TEMPERATURE
from globalValues import SCENARIO_COMPARISON_ANY
from globalValues import SCENARIO_COMPARISON_LOWER
from globalValues import SCENARIO_COMPARISONS
from classes.events.placeEvents.placeOperationEvents.placeDetectionEnded import PlaceDetectionEnded
from classes.events.placeEvents.placeOperationEvents.placeDetectionStarted import PlaceDetectionStarted
from classes.events.placeEvents.placeOperationEvents.placeMeasureChanged import PlaceMeasureChanged
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue
from classes.scenarios.scenarioTriggers.scenarioTrigger import *
from classes.tools.scenarioTools.scenarioTool import ScenarioTool

"""basic values"""
BASIC_DESCRIPTION = "instance of place scenario trigger"
BASIC_CLASS_DESCRIPTION = "class which describes a trigger of a scenario which looks at the sensors of a place"

class PlaceScenarioTrigger(ScenarioTrigger):
    """
        class which describes a trigger of a scenario: the temperature, the humidity... or a detection of a place changes

            the value is the one of the place, calculated from all its sensors (see PlaceTool): a sensor can be replaced without changing the scenario
            the events of a PlaceMonitor must be given to the ScenarioManager, see treat_event

            the scenario is launched when the value BECOMES the awaited one: a temperature which goes from 18.5 to 18 does not launch again "lower than 19"
            the first value of a place which was unknown launches the scenario too, if it is the awaited one
            (start the PlaceMonitor before the sensors answer: the values already known at its first check are not signaled)

            two scenarios are needed for a heating, with a gap between them: see create_place_gap_triggers of DeviceScenarioTool

            example, too cold in the living room:
                trigger = PlaceScenarioTrigger(placeScenarioTriggerPlaceId=livingRoom.placeId, placeScenarioTriggerValueType=MEASURE_SENSOR_TEMPERATURE, placeScenarioTriggerComparison="lower", placeScenarioTriggerValueContent=19, readOnly=False)

            example, a window is opened:
                trigger = PlaceScenarioTrigger(placeScenarioTriggerPlaceId=livingRoom.placeId, placeScenarioTriggerValueType=BINARY_SENSOR_WINDOW, placeScenarioTriggerComparison="equal", placeScenarioTriggerValueContent=True, readOnly=False)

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

                placeScenarioTriggerPlaceId: str
                placeScenarioTriggerValueType: str
                placeScenarioTriggerComparison: str
                placeScenarioTriggerValueContent: any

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

                place informations:
                    placeScenarioTriggerPlaceId: id of the room or of the exterior, "" if it is not chosen (str)
                    placeScenarioTriggerValueType: what is watched: a type of measure or of detection, see MEASURE_SENSOR_TYPES and BINARY_SENSOR_TYPES (str, example: "temperature", "humidity", "motion")
                    placeScenarioTriggerComparison: comparison between the value of the place and the awaited one (str: any, equal, different, lower, higher)
                    placeScenarioTriggerValueContent: awaited value, ignored with any (int or float for a measure, bool for a detection)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PlaceScenarioTrigger)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PlaceScenarioTrigger)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PlaceScenarioTrigger)

                check methods:
                    check_placeScenarioTriggerPlaceId_conformity: method used for check the conformity of the placeScenarioTriggerPlaceId attribute (return: bool)
                    check_placeScenarioTriggerValueType_conformity: method used for check the conformity of the placeScenarioTriggerValueType attribute (return: bool)
                    check_placeScenarioTriggerComparison_conformity: method used for check the conformity of the placeScenarioTriggerComparison attribute (return: bool)
                    check_placeScenarioTriggerValueContent_conformity: method used for check the conformity of the placeScenarioTriggerValueContent attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                trigger methods:
                    is_triggered: method used for know if the event of a place must launch the scenario (return: bool)
                    get_event_contents: method used for get the old and the new values written in the event of a place (return: tuple (old value, new value) (None: unknown))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, placeScenarioTriggerPlaceId: str = "", placeScenarioTriggerValueType: str = MEASURE_SENSOR_TEMPERATURE, placeScenarioTriggerComparison: str = SCENARIO_COMPARISON_LOWER, placeScenarioTriggerValueContent = 0, scenarioTriggerName: str = "", id: int = 0, readOnly: bool = True, classType: str = "PlaceScenarioTrigger", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PlaceScenarioTrigger", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if placeScenarioTriggerPlaceId == "" or self.check_name_conformity(placeScenarioTriggerPlaceId):
                if self.check_name_conformity(placeScenarioTriggerValueType):
                    if placeScenarioTriggerComparison in SCENARIO_COMPARISONS:
                        if HomeAutomationDeviceValue.check_value_type_conformity(placeScenarioTriggerValueContent):
                            self._placeScenarioTriggerPlaceId = placeScenarioTriggerPlaceId
                            self._placeScenarioTriggerValueType = placeScenarioTriggerValueType
                            self._placeScenarioTriggerComparison = placeScenarioTriggerComparison
                            self._placeScenarioTriggerValueContent = placeScenarioTriggerValueContent
                        else:
                            raise TypeError("placeScenarioTriggerValueContent must be a bool, a number or a short text")
                    else:
                        raise TypeError("placeScenarioTriggerComparison must be any, equal, different, lower or higher")
                else:
                    raise TypeError("placeScenarioTriggerValueType must be a short text without invisible character")
            else:
                raise TypeError("placeScenarioTriggerPlaceId must be a short text without invisible character")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def placeScenarioTriggerPlaceId(self):
        return self._placeScenarioTriggerPlaceId

    @placeScenarioTriggerPlaceId.setter
    def placeScenarioTriggerPlaceId(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._placeScenarioTriggerPlaceId = value
                self.update_update_informations()
            else:
                raise TypeError("placeScenarioTriggerPlaceId must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeScenarioTriggerValueType(self):
        return self._placeScenarioTriggerValueType

    @placeScenarioTriggerValueType.setter
    def placeScenarioTriggerValueType(self, value):
        if self.readOnly == False:
            if self.check_name_conformity(value):
                self._placeScenarioTriggerValueType = value
                self.update_update_informations()
            else:
                raise TypeError("placeScenarioTriggerValueType must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeScenarioTriggerComparison(self):
        return self._placeScenarioTriggerComparison

    @placeScenarioTriggerComparison.setter
    def placeScenarioTriggerComparison(self, value):
        if self.readOnly == False:
            if value in SCENARIO_COMPARISONS:
                self._placeScenarioTriggerComparison = value
                self.update_update_informations()
            else:
                raise TypeError("placeScenarioTriggerComparison must be any, equal, different, lower or higher")
        else:
            raise PermissionError("readOnly class")

    @property
    def placeScenarioTriggerValueContent(self):
        return self._placeScenarioTriggerValueContent

    @placeScenarioTriggerValueContent.setter
    def placeScenarioTriggerValueContent(self, value):
        if self.readOnly == False:
            if HomeAutomationDeviceValue.check_value_type_conformity(value):
                self._placeScenarioTriggerValueContent = value
                self.update_update_informations()
            else:
                raise TypeError("placeScenarioTriggerValueContent must be a bool, a number or a short text")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_placeScenarioTriggerPlaceId_conformity(self):
        """
            method used for check the placeScenarioTriggerPlaceId attribute conformity

                return:
                    bool
        """
        placeScenarioTriggerPlaceIdIsConform = False

        if self.placeScenarioTriggerPlaceId == "" or self.check_name_conformity(self.placeScenarioTriggerPlaceId):
            placeScenarioTriggerPlaceIdIsConform = True

        return placeScenarioTriggerPlaceIdIsConform

    def check_placeScenarioTriggerValueType_conformity(self):
        """
            method used for check the placeScenarioTriggerValueType attribute conformity

                return:
                    bool
        """
        placeScenarioTriggerValueTypeIsConform = False

        if self.check_name_conformity(self.placeScenarioTriggerValueType):
            placeScenarioTriggerValueTypeIsConform = True

        return placeScenarioTriggerValueTypeIsConform

    def check_placeScenarioTriggerComparison_conformity(self):
        """
            method used for check the placeScenarioTriggerComparison attribute conformity

                return:
                    bool
        """
        placeScenarioTriggerComparisonIsConform = False

        if self.placeScenarioTriggerComparison in SCENARIO_COMPARISONS:
            placeScenarioTriggerComparisonIsConform = True

        return placeScenarioTriggerComparisonIsConform

    def check_placeScenarioTriggerValueContent_conformity(self):
        """
            method used for check the placeScenarioTriggerValueContent attribute conformity

                return:
                    bool
        """
        placeScenarioTriggerValueContentIsConform = False

        if HomeAutomationDeviceValue.check_value_type_conformity(self.placeScenarioTriggerValueContent):
            placeScenarioTriggerValueContentIsConform = True

        return placeScenarioTriggerValueContentIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ScenarioTrigger.check_attributes_conformity(self):
            if (self.check_placeScenarioTriggerPlaceId_conformity()
                    and self.check_placeScenarioTriggerValueType_conformity()
                    and self.check_placeScenarioTriggerComparison_conformity()
                    and self.check_placeScenarioTriggerValueContent_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """trigger methods"""
    def is_triggered(self, event, programManagers):
        """
            method used for know if the event of a place must launch the scenario

                return:
                    bool
        """
        triggered = False

        if self.placeScenarioTriggerPlaceId != "" and isinstance(event, (PlaceMeasureChanged, PlaceDetectionStarted, PlaceDetectionEnded)):
            # the uuid of a place is its placeId
            if event.targetClassUuid == self.placeScenarioTriggerPlaceId and event.placeAttributeName == self.placeScenarioTriggerValueType:
                oldContent, newContent = self.get_event_contents(event)

                if self.placeScenarioTriggerComparison == SCENARIO_COMPARISON_ANY:
                    triggered = newContent is not None and newContent != oldContent
                else:
                    # the value was already the awaited one: nothing new (an unknown old value is never the awaited one)
                    triggered = (ScenarioTool.compare_contents(newContent, self.placeScenarioTriggerComparison, self.placeScenarioTriggerValueContent)
                                 and ScenarioTool.compare_contents(oldContent, self.placeScenarioTriggerComparison, self.placeScenarioTriggerValueContent) == False)

        return triggered

    def get_event_contents(self, event):
        """
            method used by is_triggered for get the old and the new values written in the event of a place: the events only contain texts

                example:
                    PlaceMeasureChanged, "19.5" and "18.9"      -> (19.5, 18.9)
                    PlaceDetectionStarted, "" and "True"        -> (None, True)

                return:
                    tuple (old value, new value) (None: unknown, or text which is not conform)
        """
        contents = []

        for text in (event.placeOldValue, event.placeNewValue):
            content = None

            if isinstance(event, PlaceMeasureChanged):
                try:
                    content = float(text)
                except ValueError:
                    # "": the value was unknown
                    content = None
            else:
                # the only two texts of a detection
                content = {"True": True, "False": False}.get(text)

            contents.append(content)

        return tuple(contents)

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
                    if key == "placeScenarioTriggerPlaceId":
                        self.placeScenarioTriggerPlaceId = updateData[key]
                        success = True

                    elif key == "placeScenarioTriggerValueType":
                        self.placeScenarioTriggerValueType = updateData[key]
                        success = True

                    elif key == "placeScenarioTriggerComparison":
                        self.placeScenarioTriggerComparison = updateData[key]
                        success = True

                    elif key == "placeScenarioTriggerValueContent":
                        self.placeScenarioTriggerValueContent = updateData[key]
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
                    'placeScenarioTriggerPlaceId': self.placeScenarioTriggerPlaceId,
                    'placeScenarioTriggerValueType': self.placeScenarioTriggerValueType,
                    'placeScenarioTriggerComparison': self.placeScenarioTriggerComparison,
                    'placeScenarioTriggerValueContent': self.placeScenarioTriggerValueContent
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
                    self.placeScenarioTriggerPlaceId = data['placeScenarioTriggerPlaceId']
                    self.placeScenarioTriggerValueType = data['placeScenarioTriggerValueType']
                    self.placeScenarioTriggerComparison = data['placeScenarioTriggerComparison']
                    self.placeScenarioTriggerValueContent = data['placeScenarioTriggerValueContent']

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
                placeScenarioTriggerPlaceId: {self.placeScenarioTriggerPlaceId}\n\
                placeScenarioTriggerValueType: {self.placeScenarioTriggerValueType}\n\
                placeScenarioTriggerComparison: {self.placeScenarioTriggerComparison}\n\
                placeScenarioTriggerValueContent: {self.placeScenarioTriggerValueContent}\n")
        else:
            return NOT_CONFORM_TEXT