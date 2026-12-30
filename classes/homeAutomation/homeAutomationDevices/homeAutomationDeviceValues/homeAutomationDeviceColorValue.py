"""extra import"""
import re

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import *

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device color value"
BASIC_CLASS_DESCRIPTION = "class of a value of a device which is a color"

class HomeAutomationDeviceColorValue(HomeAutomationDeviceValue):
    """
        class of a value of a device which is a color, written like in a web page: "#ff8800"
            (two characters for the red, two for the green, two for the blue: from 00 to ff, capital letters or not)

            example, the color of a lamp:
                color = HomeAutomationDeviceColorValue(homeAutomationDeviceValueKey="color", homeAutomationDeviceValueIsWritable=True, readOnly=False)

                color.request_color(255, 136, 0)    -> True, "#ff8800" is asked
                color.request_value("#00ff00")      -> True
                color.request_value("green")        -> False
                color.confirm_value("#00ff00")
                color.get_confirmed_color()         -> {"red": 0, "green": 255, "blue": 0}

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
                homeAutomationDeviceValueConfirmed: str
                homeAutomationDeviceValueRequested: str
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
                        homeAutomationDeviceValueConfirmed: last value given by the device (str (None: unknown))
                        homeAutomationDeviceValueRequested: value asked by the user and not yet confirmed by the device (str (None: nothing is asked))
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
                    check_value_type_conformity: method used for check if a value can be the content of the value: only a color like "#ff8800" (return: bool)
                    compare_values: method used for check if two colors are the same, capital letters or not (return: bool)
                    get_text_from_color: method used for get the text of a color from its red, its green and its blue (return: str ("" if a number is not conform))
                    get_color_from_text: method used for get the red, the green and the blue of a color from its text (return: dict ({} if the text is not conform))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceColorValue)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceColorValue)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceColorValue)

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
                    request_color: method used for ask a color from its red, its green and its blue (return: bool)

                get methods:
                    get_choice_name: method used for get the name of a choice from its value (return: str ("" if there is no such choice))
                    get_confirmed_color: method used for get the red, the green and the blue of the last color given by the device (return: dict ({} if it is unknown))
                    get_requested_color: method used for get the red, the green and the blue of the color asked (return: dict ({} if nothing is asked))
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
            (the white of a lamp is not a color: it is a number value apart, like the brightness)
    """

    def __init__(self, homeAutomationDeviceValueKey: str = "", homeAutomationDeviceValueName: str = "", homeAutomationDeviceValueConfirmed = None, homeAutomationDeviceValueRequested = None, homeAutomationDeviceValueChoices: list = None, homeAutomationDeviceValueIsReadable: bool = True, homeAutomationDeviceValueIsWritable: bool = False, homeAutomationDeviceValueIsSecret: bool = False, homeAutomationDeviceValueIsAdvanced: bool = False, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceColorValue", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceColorValue", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

    ###static methods###
    @staticmethod
    def check_value_type_conformity(value):
        """
            method used for check if a value can be the content of the value: only a color like "#ff8800"

                return:
                    bool
        """
        valueTypeIsConform = False

        if type(value) is str:
            # fullmatch: the whole text must be a color, nothing before and nothing after
            if re.fullmatch("#[0-9a-fA-F]{6}", value) is not None:
                valueTypeIsConform = True

        return valueTypeIsConform

    @staticmethod
    def compare_values(firstValue, secondValue):
        """
            method used for check if two colors are the same, capital letters or not

                return:
                    bool
        """
        valuesAreTheSame = False

        if type(firstValue) is str and type(secondValue) is str:
            valuesAreTheSame = firstValue.lower() == secondValue.lower()

        return valuesAreTheSame

    @staticmethod
    def get_text_from_color(red: int, green: int, blue: int):
        """
            method used for get the text of a color from its red, its green and its blue (from 0 to 255)

                example:
                    get_text_from_color(255, 136, 0) -> "#ff8800"

                return:
                    str ("" if a number is not conform)
        """
        text = "#"

        for number in (red, green, blue):
            if type(number) is int and 0 <= number <= 255:
                # 02x: number written with two characters from 0 to f
                text = text + f"{number:02x}"
            else:
                text = ""
                break

        return text

    @staticmethod
    def get_color_from_text(text: str):
        """
            method used for get the red, the green and the blue of a color from its text

                example:
                    get_color_from_text("#ff8800") -> {"red": 255, "green": 136, "blue": 0}

                return:
                    dict ({} if the text is not conform)
        """
        color = {}

        if HomeAutomationDeviceColorValue.check_value_type_conformity(text):
            # int(..., 16): the two characters are read as a number from 0 to 255
            color = {"red": int(text[1:3], 16), "green": int(text[3:5], 16), "blue": int(text[5:7], 16)}

        return color

    ###methods###
    """request methods"""
    def request_color(self, red: int, green: int, blue: int):
        """
            method used for ask a color from its red, its green and its blue (from 0 to 255)

                return:
                    bool (False if the class is locked, if the value can not be changed or if a number is not conform)
        """
        return self.request_value(self.get_text_from_color(red, green, blue))

    """get methods"""
    def get_confirmed_color(self):
        """
            method used for get the red, the green and the blue of the last color given by the device

                return:
                    dict ({} if it is unknown)
        """
        return self.get_color_from_text(self.homeAutomationDeviceValueConfirmed)

    def get_requested_color(self):
        """
            method used for get the red, the green and the blue of the color asked

                return:
                    dict ({} if nothing is asked)
        """
        return self.get_color_from_text(self.homeAutomationDeviceValueRequested)
