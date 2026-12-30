"""extra import"""
import copy
import math

"""core imports"""
from globalValues import MAX_HOME_AUTOMATION_NAME_LENGTH
from globalValues import MAX_HOME_AUTOMATION_VALUE_KEY_LENGTH
from globalValues import MAX_HOME_AUTOMATION_VALUE_TEXT_LENGTH
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device value"
BASIC_CLASS_DESCRIPTION = "class mother of all the values of a device"

class HomeAutomationDeviceValue(MainClass):
    """
        class mother of all the values of a device: brightness, color, internal setting...

            a value has two contents:
                the value asked by the user (homeAutomationDeviceValueRequested)
                the value given by the device (homeAutomationDeviceValueConfirmed)

            example, a siren which has a list of sounds:
                sound = HomeAutomationDeviceValue(homeAutomationDeviceValueKey="sound", homeAutomationDeviceValueName="sound of the siren", homeAutomationDeviceValueChoices=[{"value": 1, "name": "bell"}, {"value": 2, "name": "alarm"}], homeAutomationDeviceValueIsWritable=True, readOnly=False)

                sound.request_value(2)
                sound.is_waiting()          -> True
                sound.confirm_value(2)
                sound.is_waiting()          -> False
                sound.get_choice_name(2)    -> "alarm"

            example of mod, a value which only accepts even numbers:
                class EvenValue(HomeAutomationDeviceValue):
                    @staticmethod
                    def check_value_type_conformity(value):
                        return HomeAutomationDeviceValue.check_value_type_conformity(value) and type(value) is int and value % 2 == 0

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
                    check_value_type_conformity: method used for check if a value can be the content of the value: bool, number or text (return: bool)
                    compare_values: method used for check if two values are the same, True is not 1 (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceValue)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceValue)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceValue)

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

                get methods:
                    get_choice_name: method used for get the name of a choice from its value (return: str ("" if there is no such choice))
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
    """

    def __init__(self, homeAutomationDeviceValueKey: str = "", homeAutomationDeviceValueName: str = "", homeAutomationDeviceValueConfirmed = None, homeAutomationDeviceValueRequested = None, homeAutomationDeviceValueChoices: list = None, homeAutomationDeviceValueIsReadable: bool = True, homeAutomationDeviceValueIsWritable: bool = False, homeAutomationDeviceValueIsSecret: bool = False, homeAutomationDeviceValueIsAdvanced: bool = False, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceValue", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceValue", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if homeAutomationDeviceValueChoices is None:
                homeAutomationDeviceValueChoices = []

            if (homeAutomationDeviceValueKey == "" or self.check_key_conformity(homeAutomationDeviceValueKey)) == False:
                raise TypeError("homeAutomationDeviceValueKey must be a short text without invisible character")

            if (homeAutomationDeviceValueName == "" or self.check_name_conformity(homeAutomationDeviceValueName)) == False:
                raise TypeError("homeAutomationDeviceValueName must be a short text without invisible character")

            if (homeAutomationDeviceValueConfirmed is None or self.check_value_type_conformity(homeAutomationDeviceValueConfirmed)) == False:
                raise TypeError("homeAutomationDeviceValueConfirmed must have the type of the value, or be None")

            if self.check_choices_conformity(homeAutomationDeviceValueChoices) == False:
                raise TypeError("homeAutomationDeviceValueChoices must be list of different choices: {'value': ..., 'name': ...}")

            if self.check_attribute_type_conformity(homeAutomationDeviceValueIsReadable, bool) == False:
                raise TypeError("homeAutomationDeviceValueIsReadable must be bool")

            if self.check_attribute_type_conformity(homeAutomationDeviceValueIsWritable, bool) == False:
                raise TypeError("homeAutomationDeviceValueIsWritable must be bool")

            if self.check_attribute_type_conformity(homeAutomationDeviceValueIsSecret, bool) == False:
                raise TypeError("homeAutomationDeviceValueIsSecret must be bool")

            if self.check_attribute_type_conformity(homeAutomationDeviceValueIsAdvanced, bool) == False:
                raise TypeError("homeAutomationDeviceValueIsAdvanced must be bool")

            self._homeAutomationDeviceValueKey = homeAutomationDeviceValueKey
            self._homeAutomationDeviceValueName = homeAutomationDeviceValueName
            self._homeAutomationDeviceValueConfirmed = homeAutomationDeviceValueConfirmed

            # copy: the list given can be changed later without effect on the class
            self._homeAutomationDeviceValueChoices = copy.deepcopy(homeAutomationDeviceValueChoices)

            self._homeAutomationDeviceValueIsReadable = homeAutomationDeviceValueIsReadable
            self._homeAutomationDeviceValueIsWritable = homeAutomationDeviceValueIsWritable
            self._homeAutomationDeviceValueIsSecret = homeAutomationDeviceValueIsSecret
            self._homeAutomationDeviceValueIsAdvanced = homeAutomationDeviceValueIsAdvanced

            # after the others: the value asked depends on the choices and on the right to write
            if (homeAutomationDeviceValueRequested is None or self.check_request_conformity(homeAutomationDeviceValueRequested)) == False:
                raise TypeError("homeAutomationDeviceValueRequested must be a value accepted by the device, or None")

            self._homeAutomationDeviceValueRequested = homeAutomationDeviceValueRequested

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_key_conformity(key):
        """
            method used for check if a value can be the key of a value: a text of 1 to 200 visible characters

                return:
                    bool
        """
        keyIsConform = False

        if MainClass.check_attribute_type_conformity(key, str):
            if 0 < len(key) <= MAX_HOME_AUTOMATION_VALUE_KEY_LENGTH and key.isprintable() and key.strip() == key:
                keyIsConform = True

        return keyIsConform

    @staticmethod
    def check_name_conformity(name):
        """
            method used for check if a value can be the name of a value or of a choice: a text of 1 to 100 visible characters
            (the names are written in the logs: a line break would allow to write a false line)

                return:
                    bool
        """
        nameIsConform = False

        if MainClass.check_attribute_type_conformity(name, str):
            if 0 < len(name) <= MAX_HOME_AUTOMATION_NAME_LENGTH and name.isprintable() and name.strip() == name:
                nameIsConform = True

        return nameIsConform

    @staticmethod
    def check_value_type_conformity(value):
        """
            method used for check if a value can be the content of the value: a bool, a number or a text of 1000 characters maximum
            (a daughter writes its own method for accept only one type)

                return:
                    bool
        """
        valueTypeIsConform = False

        if type(value) in (bool, int):
            valueTypeIsConform = True

        elif type(value) is float:
            # infinite and "not a number" can not be sent to a device
            valueTypeIsConform = math.isfinite(value)

        elif type(value) is str:
            valueTypeIsConform = len(value) <= MAX_HOME_AUTOMATION_VALUE_TEXT_LENGTH

        return valueTypeIsConform

    @staticmethod
    def compare_values(firstValue, secondValue):
        """
            method used for check if two values are the same
            (for python True == 1: here they are different, but 20 and 20.0 are the same)

                return:
                    bool
        """
        valuesAreTheSame = False

        if (type(firstValue) is bool) == (type(secondValue) is bool):
            valuesAreTheSame = firstValue == secondValue

        return valuesAreTheSame

    ###Properties###
    @property
    def homeAutomationDeviceValueKey(self):
        return self._homeAutomationDeviceValueKey

    @homeAutomationDeviceValueKey.setter
    def homeAutomationDeviceValueKey(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def homeAutomationDeviceValueName(self):
        return self._homeAutomationDeviceValueName

    @homeAutomationDeviceValueName.setter
    def homeAutomationDeviceValueName(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._homeAutomationDeviceValueName = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceValueName must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceValueConfirmed(self):
        return self._homeAutomationDeviceValueConfirmed

    @homeAutomationDeviceValueConfirmed.setter
    def homeAutomationDeviceValueConfirmed(self, value):
        if self.readOnly == False:
            if value is None or self.check_value_type_conformity(value):
                self._homeAutomationDeviceValueConfirmed = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceValueConfirmed must have the type of the value, or be None")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceValueRequested(self):
        return self._homeAutomationDeviceValueRequested

    @homeAutomationDeviceValueRequested.setter
    def homeAutomationDeviceValueRequested(self, value):
        if self.readOnly == False:
            if value is None or self.check_request_conformity(value):
                self._homeAutomationDeviceValueRequested = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceValueRequested must be a value accepted by the device, or None")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceValueChoices(self):
        # copy: a change of the list given has no effect on the class
        return copy.deepcopy(self._homeAutomationDeviceValueChoices)

    @homeAutomationDeviceValueChoices.setter
    def homeAutomationDeviceValueChoices(self, value):
        if self.readOnly == False:
            if self.check_choices_conformity(value):
                self._homeAutomationDeviceValueChoices = copy.deepcopy(value)
                self.cancel_impossible_request()
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceValueChoices must be list of different choices: {'value': ..., 'name': ...}")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceValueIsReadable(self):
        return self._homeAutomationDeviceValueIsReadable

    @homeAutomationDeviceValueIsReadable.setter
    def homeAutomationDeviceValueIsReadable(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._homeAutomationDeviceValueIsReadable = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceValueIsReadable must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceValueIsWritable(self):
        return self._homeAutomationDeviceValueIsWritable

    @homeAutomationDeviceValueIsWritable.setter
    def homeAutomationDeviceValueIsWritable(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._homeAutomationDeviceValueIsWritable = value
                self.cancel_impossible_request()
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceValueIsWritable must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceValueIsSecret(self):
        return self._homeAutomationDeviceValueIsSecret

    @homeAutomationDeviceValueIsSecret.setter
    def homeAutomationDeviceValueIsSecret(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._homeAutomationDeviceValueIsSecret = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceValueIsSecret must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceValueIsAdvanced(self):
        return self._homeAutomationDeviceValueIsAdvanced

    @homeAutomationDeviceValueIsAdvanced.setter
    def homeAutomationDeviceValueIsAdvanced(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._homeAutomationDeviceValueIsAdvanced = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceValueIsAdvanced must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_homeAutomationDeviceValueKey_conformity(self):
        """
            method used for check the homeAutomationDeviceValueKey attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceValueKeyIsConform = False

        if self.homeAutomationDeviceValueKey == "" or self.check_key_conformity(self.homeAutomationDeviceValueKey):
            homeAutomationDeviceValueKeyIsConform = True

        return homeAutomationDeviceValueKeyIsConform

    def check_homeAutomationDeviceValueName_conformity(self):
        """
            method used for check the homeAutomationDeviceValueName attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceValueNameIsConform = False

        if self.homeAutomationDeviceValueName == "" or self.check_name_conformity(self.homeAutomationDeviceValueName):
            homeAutomationDeviceValueNameIsConform = True

        return homeAutomationDeviceValueNameIsConform

    def check_homeAutomationDeviceValueConfirmed_conformity(self):
        """
            method used for check the homeAutomationDeviceValueConfirmed attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceValueConfirmedIsConform = False

        if self.homeAutomationDeviceValueConfirmed is None or self.check_value_type_conformity(self.homeAutomationDeviceValueConfirmed):
            homeAutomationDeviceValueConfirmedIsConform = True

        return homeAutomationDeviceValueConfirmedIsConform

    def check_homeAutomationDeviceValueRequested_conformity(self):
        """
            method used for check the homeAutomationDeviceValueRequested attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceValueRequestedIsConform = False

        if self.homeAutomationDeviceValueRequested is None or self.check_request_conformity(self.homeAutomationDeviceValueRequested):
            homeAutomationDeviceValueRequestedIsConform = True

        return homeAutomationDeviceValueRequestedIsConform

    def check_homeAutomationDeviceValueChoices_conformity(self):
        """
            method used for check the homeAutomationDeviceValueChoices attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceValueChoicesIsConform = False

        if self.check_choices_conformity(self._homeAutomationDeviceValueChoices):
            homeAutomationDeviceValueChoicesIsConform = True

        return homeAutomationDeviceValueChoicesIsConform

    def check_homeAutomationDeviceValueIsReadable_conformity(self):
        """
            method used for check the homeAutomationDeviceValueIsReadable attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceValueIsReadableIsConform = False

        if self.check_attribute_type_conformity(self.homeAutomationDeviceValueIsReadable, bool):
            homeAutomationDeviceValueIsReadableIsConform = True

        return homeAutomationDeviceValueIsReadableIsConform

    def check_homeAutomationDeviceValueIsWritable_conformity(self):
        """
            method used for check the homeAutomationDeviceValueIsWritable attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceValueIsWritableIsConform = False

        if self.check_attribute_type_conformity(self.homeAutomationDeviceValueIsWritable, bool):
            homeAutomationDeviceValueIsWritableIsConform = True

        return homeAutomationDeviceValueIsWritableIsConform

    def check_homeAutomationDeviceValueIsSecret_conformity(self):
        """
            method used for check the homeAutomationDeviceValueIsSecret attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceValueIsSecretIsConform = False

        if self.check_attribute_type_conformity(self.homeAutomationDeviceValueIsSecret, bool):
            homeAutomationDeviceValueIsSecretIsConform = True

        return homeAutomationDeviceValueIsSecretIsConform

    def check_homeAutomationDeviceValueIsAdvanced_conformity(self):
        """
            method used for check the homeAutomationDeviceValueIsAdvanced attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceValueIsAdvancedIsConform = False

        if self.check_attribute_type_conformity(self.homeAutomationDeviceValueIsAdvanced, bool):
            homeAutomationDeviceValueIsAdvancedIsConform = True

        return homeAutomationDeviceValueIsAdvancedIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        # the choices before the value asked, which depends on them
        if MainClass.check_attributes_conformity(self):
            if (self.check_homeAutomationDeviceValueKey_conformity()
                    and self.check_homeAutomationDeviceValueName_conformity()
                    and self.check_homeAutomationDeviceValueConfirmed_conformity()
                    and self.check_homeAutomationDeviceValueChoices_conformity()
                    and self.check_homeAutomationDeviceValueRequested_conformity()
                    and self.check_homeAutomationDeviceValueIsReadable_conformity()
                    and self.check_homeAutomationDeviceValueIsWritable_conformity()
                    and self.check_homeAutomationDeviceValueIsSecret_conformity()
                    and self.check_homeAutomationDeviceValueIsAdvanced_conformity()):
                attributesAreConform = True

        return attributesAreConform

    def check_choices_conformity(self, choices):
        """
            method used for check if a value is a list of conform choices, all different ([]: no list of choices)

                return:
                    bool
        """
        choicesAreConform = False
        values = []

        if self.check_attribute_type_conformity(choices, list):
            choicesAreConform = True

            # only one bad choice is enough for refuse the list
            for choice in choices:
                if (self.check_attribute_type_conformity(choice, dict)
                        and choice.keys() == {"value", "name"}
                        and self.check_value_type_conformity(choice["value"])
                        and self.check_name_conformity(choice["name"])
                        and any(self.compare_values(choice["value"], value) for value in values) == False):
                    values.append(choice["value"])
                else:
                    choicesAreConform = False
                    break

        return choicesAreConform

    def check_value_conformity(self, value):
        """
            method used for check if the device accepts a value: it has the awaited type and it is in the choices, if there are choices

                return:
                    bool
        """
        valueIsConform = False

        if self.check_value_type_conformity(value):
            if self._homeAutomationDeviceValueChoices == []:
                valueIsConform = True

            for choice in self._homeAutomationDeviceValueChoices:
                if self.compare_values(choice["value"], value):
                    valueIsConform = True
                    break

        return valueIsConform

    def check_request_conformity(self, value):
        """
            method used for check if a value can be asked: the user can change the value and the device accepts it

                return:
                    bool
        """
        requestIsConform = False

        if self.homeAutomationDeviceValueIsWritable and self.check_value_conformity(value):
            requestIsConform = True

        return requestIsConform

    """request methods"""
    def request_value(self, value):
        """
            method used for ask a new value: it is waiting until the device confirms it
            (the class does not send anything: the protocol of the device reads the value asked)

                return:
                    bool (False if the class is locked, if the value can not be changed or if the device does not accept it)
        """
        success = False

        if self.readOnly == False:
            if self.check_request_conformity(value):
                self.homeAutomationDeviceValueRequested = value
                success = True

        return success

    def cancel_request(self):
        """
            method used for forget the value asked

                return:
                    bool (False if the class is locked or if nothing is asked)
        """
        success = False

        if self.readOnly == False:
            if self.is_waiting():
                self.homeAutomationDeviceValueRequested = None
                success = True

        return success

    def cancel_impossible_request(self):
        """
            method used for forget the value asked if the device does not accept it anymore, called when the rules of the value change

                return:
                    bool (True if a request is cancelled)
        """
        success = False

        if self.is_waiting():
            if self.check_request_conformity(self.homeAutomationDeviceValueRequested) == False:
                success = self.cancel_request()

        return success

    def confirm_value(self, value):
        """
            method used for note the value given by the device: if it is the value asked, nothing is waiting anymore
            (only the type is checked: a device can give a value out of its choices, and it is right)

                return:
                    bool (False if the class is locked or if the value does not have the awaited type)
        """
        success = False

        if self.readOnly == False:
            if self.check_value_type_conformity(value):
                self.homeAutomationDeviceValueConfirmed = value

                if self.is_waiting() and self.compare_values(self.homeAutomationDeviceValueRequested, value):
                    self.cancel_request()

                success = True

        return success

    def is_waiting(self):
        """
            method used for know if a value is asked and not yet confirmed by the device

                return:
                    bool
        """
        return self.homeAutomationDeviceValueRequested is not None

    """get methods"""
    def get_choice_name(self, value):
        """
            method used for get the name of a choice from its value

                return:
                    str ("" if there is no such choice)
        """
        choiceName = ""

        for choice in self._homeAutomationDeviceValueChoices:
            if self.compare_values(choice["value"], value):
                choiceName = choice["name"]
                break

        return choiceName

    def get_hidden_attributes_names(self):
        """
            method used for get the names of the attributes which are not written in an event: the contents of a secret value
            (HomeAutomationDeviceValueDiffChecked replaces their values. Written again by a daughter or a mod which has other private informations)

                return:
                    list(str) ([] if the value is not secret)
        """
        hiddenAttributesNames = []

        if self.homeAutomationDeviceValueIsSecret:
            hiddenAttributesNames = ["homeAutomationDeviceValueConfirmed", "homeAutomationDeviceValueRequested"]

        return hiddenAttributesNames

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
                    if key == "homeAutomationDeviceValueName":
                        self.homeAutomationDeviceValueName = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceValueConfirmed":
                        self.homeAutomationDeviceValueConfirmed = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceValueChoices":
                        self.homeAutomationDeviceValueChoices = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceValueIsReadable":
                        self.homeAutomationDeviceValueIsReadable = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceValueIsWritable":
                        self.homeAutomationDeviceValueIsWritable = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceValueIsSecret":
                        self.homeAutomationDeviceValueIsSecret = updateData[key]
                        success = True

                    elif key == "homeAutomationDeviceValueIsAdvanced":
                        self.homeAutomationDeviceValueIsAdvanced = updateData[key]
                        success = True

                    else:
                        pass

                # after the other keys: the value asked depends on the choices and on the right to write
                if "homeAutomationDeviceValueRequested" in updateData.keys():
                    self.homeAutomationDeviceValueRequested = updateData["homeAutomationDeviceValueRequested"]
                    success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict
            (a secret value is in the dict: the protocol needs it, the program must not write this dict in a log)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'homeAutomationDeviceValueKey': self.homeAutomationDeviceValueKey,
                    'homeAutomationDeviceValueName': self.homeAutomationDeviceValueName,
                    'homeAutomationDeviceValueConfirmed': self.homeAutomationDeviceValueConfirmed,
                    'homeAutomationDeviceValueRequested': self.homeAutomationDeviceValueRequested,
                    'homeAutomationDeviceValueChoices': self.homeAutomationDeviceValueChoices,
                    'homeAutomationDeviceValueIsReadable': self.homeAutomationDeviceValueIsReadable,
                    'homeAutomationDeviceValueIsWritable': self.homeAutomationDeviceValueIsWritable,
                    'homeAutomationDeviceValueIsSecret': self.homeAutomationDeviceValueIsSecret,
                    'homeAutomationDeviceValueIsAdvanced': self.homeAutomationDeviceValueIsAdvanced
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
                    if (data['homeAutomationDeviceValueKey'] == "" or self.check_key_conformity(data['homeAutomationDeviceValueKey'])) == False:
                        raise TypeError("homeAutomationDeviceValueKey must be a short text without invisible character")

                    # _homeAutomationDeviceValueKey: its property is readonly
                    self._homeAutomationDeviceValueKey = data['homeAutomationDeviceValueKey']
                    self.homeAutomationDeviceValueName = data['homeAutomationDeviceValueName']
                    self.homeAutomationDeviceValueConfirmed = data['homeAutomationDeviceValueConfirmed']
                    self.homeAutomationDeviceValueChoices = data['homeAutomationDeviceValueChoices']
                    self.homeAutomationDeviceValueIsReadable = data['homeAutomationDeviceValueIsReadable']
                    self.homeAutomationDeviceValueIsWritable = data['homeAutomationDeviceValueIsWritable']
                    self.homeAutomationDeviceValueIsSecret = data['homeAutomationDeviceValueIsSecret']
                    self.homeAutomationDeviceValueIsAdvanced = data['homeAutomationDeviceValueIsAdvanced']

                    # after the others: the value asked depends on the choices and on the right to write
                    self.homeAutomationDeviceValueRequested = data['homeAutomationDeviceValueRequested']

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
            (a secret value is hidden, the text can be written in a log)

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        confirmedText = repr(self.homeAutomationDeviceValueConfirmed)
        requestedText = repr(self.homeAutomationDeviceValueRequested)

        if self.homeAutomationDeviceValueIsSecret:
            confirmedText = "hidden"
            requestedText = "hidden"

        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                homeAutomationDeviceValueKey: {self.homeAutomationDeviceValueKey}\n\
                homeAutomationDeviceValueName: {self.homeAutomationDeviceValueName}\n\
                homeAutomationDeviceValueConfirmed: {confirmedText}\n\
                homeAutomationDeviceValueRequested: {requestedText}\n\
                homeAutomationDeviceValueIsReadable: {self.homeAutomationDeviceValueIsReadable}\n\
                homeAutomationDeviceValueIsWritable: {self.homeAutomationDeviceValueIsWritable}\n\
                homeAutomationDeviceValueIsSecret: {self.homeAutomationDeviceValueIsSecret}\n\
                homeAutomationDeviceValueIsAdvanced: {self.homeAutomationDeviceValueIsAdvanced}\n")
        else:
            return NOT_CONFORM_TEXT
