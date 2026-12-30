"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import *

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device choice value"
BASIC_CLASS_DESCRIPTION = "class of a value of a device which is chosen in a list"

class HomeAutomationDeviceChoiceValue(HomeAutomationDeviceValue):
    """
        class of a value of a device which is chosen in a list: a mode of heating, a sound, an effect of light...
            (the user sees the name of the choice, the device receives its value)

            example, the mode of a heating:
                mode = HomeAutomationDeviceChoiceValue(homeAutomationDeviceValueKey="mode", homeAutomationDeviceValueChoices=[{"value": 0, "name": "off"}, {"value": 1, "name": "comfort"}, {"value": 11, "name": "economy"}], homeAutomationDeviceValueIsWritable=True, readOnly=False)

                mode.get_choices_names()            -> ["off", "comfort", "economy"]
                mode.request_choice("economy")      -> True, the value 11 is asked
                mode.request_choice("holiday")      -> False, there is no such choice
                mode.confirm_value(11)
                mode.get_confirmed_choice_name()    -> "economy"

            heritage:
                HomeAutomationDeviceValue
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

                homeAutomationDeviceValueKey: str
                homeAutomationDeviceValueName: str
                homeAutomationDeviceValueConfirmed: bool, int, float or str
                homeAutomationDeviceValueRequested: bool, int, float or str
                homeAutomationDeviceValueChoices: list
                homeAutomationDeviceValueIsReadable: bool
                homeAutomationDeviceValueIsWritable: bool
                homeAutomationDeviceValueIsSecret: bool
                homeAutomationDeviceValueIsAdvanced: bool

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

                home automation device value informations:
                    homeAutomationDeviceValueKey: technical name of the value, given by the protocol, unique in the device, it never changes, "" if it is unknown (str) (readonly)
                    homeAutomationDeviceValueName: name of the value, shown to the user, "" if it is unknown (str)

                    content informations:
                        homeAutomationDeviceValueConfirmed: last value given by the device (bool, int, float or str (None: unknown))
                        homeAutomationDeviceValueRequested: value asked by the user and not yet confirmed by the device (bool, int, float or str (None: nothing is asked))
                        homeAutomationDeviceValueChoices: only values accepted by the device, with the name shown to the user, example: [{"value": 0, "name": "off"}, {"value": 1, "name": "blinking"}] (list(dict) ([]: no list of choices))

                    rights informations:
                        homeAutomationDeviceValueIsReadable: allow to know if the device gives this value (bool)
                        homeAutomationDeviceValueIsWritable: allow to know if the user can change this value, False by default (bool)

                    display informations:
                        homeAutomationDeviceValueIsSecret: allow to know if the value must be hidden (code of a door...), it is then never in the text of the class (bool)
                        homeAutomationDeviceValueIsAdvanced: allow to know if the value is an internal setting, to show only to an experienced user (bool)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active, the user can disable an element without removing it (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    check_key_conformity: method used for check if a value can be the key of a value (return: bool)
                    check_name_conformity: method used for check if a value can be the name of a value or of a choice (return: bool)
                    check_value_type_conformity: method used for check if a value can be the content of the value: a bool, a number or a text (return: bool)
                    compare_values: method used for check if two values are the same, True is not 1 (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceChoiceValue)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceChoiceValue)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceChoiceValue)

                check methods:
                    check_homeAutomationDeviceValueKey_conformity: method used for check the conformity of the homeAutomationDeviceValueKey attribute (return: bool)
                    check_homeAutomationDeviceValueName_conformity: method used for check the conformity of the homeAutomationDeviceValueName attribute (return: bool)
                    check_homeAutomationDeviceValueConfirmed_conformity: method used for check the conformity of the homeAutomationDeviceValueConfirmed attribute (return: bool)
                    check_homeAutomationDeviceValueRequested_conformity: method used for check the conformity of the homeAutomationDeviceValueRequested attribute (return: bool)
                    check_homeAutomationDeviceValueChoices_conformity: method used for check the conformity of the homeAutomationDeviceValueChoices attribute (return: bool)
                    check_homeAutomationDeviceValueIsReadable_conformity: method used for check the conformity of the homeAutomationDeviceValueIsReadable attribute (return: bool)
                    check_homeAutomationDeviceValueIsWritable_conformity: method used for check the conformity of the homeAutomationDeviceValueIsWritable attribute (return: bool)
                    check_homeAutomationDeviceValueIsSecret_conformity: method used for check the conformity of the homeAutomationDeviceValueIsSecret attribute (return: bool)
                    check_homeAutomationDeviceValueIsAdvanced_conformity: method used for check the conformity of the homeAutomationDeviceValueIsAdvanced attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)
                    check_choices_conformity: method used for check if a value is a list of conform choices, all different (return: bool)
                    check_value_conformity: method used for check if the device accepts a value: its type and the choices (return: bool)
                    check_request_conformity: method used for check if a value can be asked: the value is writable and the device accepts it (return: bool)

                request methods:
                    request_value: method used for ask a new value, it is sent to the device by its protocol (return: bool)
                    cancel_request: method used for forget the value asked (return: bool)
                    cancel_impossible_request: method used for forget the value asked if the device does not accept it anymore (return: bool)
                    confirm_value: method used for note the value given by the device (return: bool)
                    is_waiting: method used for know if a value is asked and not yet confirmed (return: bool)
                    request_choice: method used for ask a choice from its name (return: bool)

                get methods:
                    get_choice_name: method used for get the name of a choice from its value (return: str ("" if there is no such choice))
                    get_choices_names: method used for get the names of all the choices, for example for show them in a list (return: list(str))
                    get_confirmed_choice_name: method used for get the name of the last choice given by the device (return: str ("" if it is unknown or out of the choices))
                    get_requested_choice_name: method used for get the name of the choice asked (return: str ("" if nothing is asked))
                    get_hidden_attributes_names: method used for get the names of the attributes which are not written in an event (return: list(str))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class, a secret value is hidden (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (the class never speaks to the device: the protocol reads the value asked, sends it, then notes the value given by the device)
            (the value given by the device is always accepted, even out of the choices: the device is right)
            (the value asked is kept until the device confirms it: a device on battery can answer several hours later)
            (a value which is not readable is never confirmed by the device: its protocol cancels the request once it is sent)
            (a secret value is hidden in the text of the class, but it is in to_dict: the protocol needs it)
            (without choices, nothing can be asked: the protocol gives the choices of the device)
            (two choices can not have the same name: the user would not know which one to choose)
    """

    def __init__(self, homeAutomationDeviceValueKey: str = "", homeAutomationDeviceValueName: str = "", homeAutomationDeviceValueConfirmed = None, homeAutomationDeviceValueRequested = None, homeAutomationDeviceValueChoices: list = None, homeAutomationDeviceValueIsReadable: bool = True, homeAutomationDeviceValueIsWritable: bool = False, homeAutomationDeviceValueIsSecret: bool = False, homeAutomationDeviceValueIsAdvanced: bool = False, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceChoiceValue", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceChoiceValue", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            HomeAutomationDeviceValue.__init__(self,
                                               homeAutomationDeviceValueKey=homeAutomationDeviceValueKey,
                                               homeAutomationDeviceValueName=homeAutomationDeviceValueName,
                                               homeAutomationDeviceValueConfirmed=homeAutomationDeviceValueConfirmed,
                                               homeAutomationDeviceValueRequested=homeAutomationDeviceValueRequested,
                                               homeAutomationDeviceValueChoices=homeAutomationDeviceValueChoices,
                                               homeAutomationDeviceValueIsReadable=homeAutomationDeviceValueIsReadable,
                                               homeAutomationDeviceValueIsWritable=homeAutomationDeviceValueIsWritable,
                                               homeAutomationDeviceValueIsSecret=homeAutomationDeviceValueIsSecret,
                                               homeAutomationDeviceValueIsAdvanced=homeAutomationDeviceValueIsAdvanced,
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

        except Exception as error:
            raise error

    ###methods###
    """check methods"""
    def check_choices_conformity(self, choices):
        """
            method used for check if a value is a list of conform choices: the values and the names are all different

                return:
                    bool
        """
        choicesAreConform = False
        names = []

        if HomeAutomationDeviceValue.check_choices_conformity(self, choices):
            for choice in choices:
                if choice["name"] not in names:
                    names.append(choice["name"])

            if len(names) == len(choices):
                choicesAreConform = True

        return choicesAreConform

    def check_value_conformity(self, value):
        """
            method used for check if the device accepts a value: it must be in the choices

                return:
                    bool (False if there are no choices)
        """
        valueIsConform = False

        if self._homeAutomationDeviceValueChoices != [] and HomeAutomationDeviceValue.check_value_conformity(self, value):
            valueIsConform = True

        return valueIsConform

    """request methods"""
    def request_choice(self, choiceName: str):
        """
            method used for ask a choice from its name

                return:
                    bool (False if the class is locked, if the value can not be changed or if there is no such choice)
        """
        success = False

        for choice in self._homeAutomationDeviceValueChoices:
            if choice["name"] == choiceName:
                success = self.request_value(choice["value"])
                break

        return success

    """get methods"""
    def get_choices_names(self):
        """
            method used for get the names of all the choices, for example for show them in a list

                return:
                    list(str) ([] if there are no choices)
        """
        choicesNames = []

        for choice in self._homeAutomationDeviceValueChoices:
            choicesNames.append(choice["name"])

        return choicesNames

    def get_confirmed_choice_name(self):
        """
            method used for get the name of the last choice given by the device

                return:
                    str ("" if it is unknown or out of the choices)
        """
        return self.get_choice_name(self.homeAutomationDeviceValueConfirmed)

    def get_requested_choice_name(self):
        """
            method used for get the name of the choice asked

                return:
                    str ("" if nothing is asked)
        """
        return self.get_choice_name(self.homeAutomationDeviceValueRequested)
