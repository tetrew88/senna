"""core imports"""
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import *

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device number value"
BASIC_CLASS_DESCRIPTION = "class of a value of a device which is a number"

class HomeAutomationDeviceNumberValue(HomeAutomationDeviceValue):
    """
        class of a value of a device which is a number: a brightness, a temperature, a delay...

            example, the brightness of a lamp:
                brightness = HomeAutomationDeviceNumberValue(homeAutomationDeviceValueKey="brightness", homeAutomationDeviceValueName="brightness", homeAutomationDeviceNumberValueUnit="%", homeAutomationDeviceNumberValueMinimum=0, homeAutomationDeviceNumberValueMaximum=99, homeAutomationDeviceValueIsWritable=True, readOnly=False)

                brightness.request_value(50)        -> True
                brightness.request_value(150)       -> False, the lamp does not accept it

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
                homeAutomationDeviceValueConfirmed: int or float
                homeAutomationDeviceValueRequested: int or float
                homeAutomationDeviceValueChoices: list
                homeAutomationDeviceValueIsReadable: bool
                homeAutomationDeviceValueIsWritable: bool
                homeAutomationDeviceValueIsSecret: bool
                homeAutomationDeviceValueIsAdvanced: bool

                homeAutomationDeviceNumberValueUnit: str
                homeAutomationDeviceNumberValueMinimum: int or float
                homeAutomationDeviceNumberValueMaximum: int or float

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
                        homeAutomationDeviceValueConfirmed: last value given by the device (int or float (None: unknown))
                        homeAutomationDeviceValueRequested: value asked by the user and not yet confirmed by the device (int or float (None: nothing is asked))
                        homeAutomationDeviceValueChoices: only values accepted by the device, with the name shown to the user, example: [{"value": 0, "name": "off"}, {"value": 1, "name": "blinking"}] (list(dict) ([]: no list of choices))

                    rights informations:
                        homeAutomationDeviceValueIsReadable: allow to know if the device gives this value (bool)
                        homeAutomationDeviceValueIsWritable: allow to know if the user can change this value, False by default (bool)

                    display informations:
                        homeAutomationDeviceValueIsSecret: allow to know if the value must be hidden (code of a door...), it is then never in the text of the class (bool)
                        homeAutomationDeviceValueIsAdvanced: allow to know if the value is an internal setting, to show only to an experienced user (bool)

                home automation device number value informations:
                    homeAutomationDeviceNumberValueUnit: unit shown to the user (%, °C, s...), "" if there is none (str)
                    homeAutomationDeviceNumberValueMinimum: smallest number accepted by the device (int or float (None: no limit))
                    homeAutomationDeviceNumberValueMaximum: biggest number accepted by the device (int or float (None: no limit))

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
                    check_value_type_conformity: method used for check if a value can be the content of the value: only a number (return: bool)
                    compare_values: method used for check if two values are the same, True is not 1 (return: bool)
                    check_limits_conformity: method used for check if two numbers can be the minimum and the maximum of the value (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceNumberValue)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceNumberValue)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceNumberValue)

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
                    check_homeAutomationDeviceNumberValueUnit_conformity: method used for check the conformity of the homeAutomationDeviceNumberValueUnit attribute (return: bool)
                    check_homeAutomationDeviceNumberValueMinimum_conformity: method used for check the conformity of the homeAutomationDeviceNumberValueMinimum attribute (return: bool)
                    check_homeAutomationDeviceNumberValueMaximum_conformity: method used for check the conformity of the homeAutomationDeviceNumberValueMaximum attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)
                    check_choices_conformity: method used for check if a value is a list of conform choices, all different (return: bool)
                    check_value_conformity: method used for check if the device accepts a value: its type, the choices and the limits (return: bool)
                    check_request_conformity: method used for check if a value can be asked: the value is writable and the device accepts it (return: bool)

                limits methods:
                    set_limits: method used for change the minimum and the maximum together (return: bool)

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
            (the value given by the device is always accepted, even out of the choices or of the limits: the device is right)
            (the value asked is kept until the device confirms it: a device on battery can answer several hours later)
            (a value which is not readable is never confirmed by the device: its protocol cancels the request once it is sent)
            (a secret value is hidden in the text of the class, but it is in to_dict: the protocol needs it)
            (if the limits change and the value asked is out of them, the request is cancelled)
    """

    def __init__(self, homeAutomationDeviceNumberValueUnit: str = "", homeAutomationDeviceNumberValueMinimum: float = None, homeAutomationDeviceNumberValueMaximum: float = None, homeAutomationDeviceValueKey: str = "", homeAutomationDeviceValueName: str = "", homeAutomationDeviceValueConfirmed = None, homeAutomationDeviceValueRequested = None, homeAutomationDeviceValueChoices: list = None, homeAutomationDeviceValueIsReadable: bool = True, homeAutomationDeviceValueIsWritable: bool = False, homeAutomationDeviceValueIsSecret: bool = False, homeAutomationDeviceValueIsAdvanced: bool = False, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceNumberValue", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceNumberValue", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            if (homeAutomationDeviceNumberValueUnit == "" or self.check_name_conformity(homeAutomationDeviceNumberValueUnit)) == False:
                raise TypeError("homeAutomationDeviceNumberValueUnit must be a short text without invisible character")

            if self.check_limits_conformity(homeAutomationDeviceNumberValueMinimum, homeAutomationDeviceNumberValueMaximum) == False:
                raise TypeError("homeAutomationDeviceNumberValueMinimum and homeAutomationDeviceNumberValueMaximum must be numbers or None, the minimum can not be bigger than the maximum")

            # before the mother: its __init__ checks the value asked, which depends on the limits
            self._homeAutomationDeviceNumberValueUnit = homeAutomationDeviceNumberValueUnit
            self._homeAutomationDeviceNumberValueMinimum = homeAutomationDeviceNumberValueMinimum
            self._homeAutomationDeviceNumberValueMaximum = homeAutomationDeviceNumberValueMaximum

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
            method used for check if a value can be the content of the value: only a number, True and False are refused

                return:
                    bool
        """
        return type(value) in (int, float) and HomeAutomationDeviceValue.check_value_type_conformity(value)

    @staticmethod
    def check_limits_conformity(minimum, maximum):
        """
            method used for check if two numbers can be the minimum and the maximum of the value
            (None: no limit, the minimum can not be bigger than the maximum)

                return:
                    bool
        """
        limitsAreConform = False

        if minimum is None or HomeAutomationDeviceNumberValue.check_value_type_conformity(minimum):
            if maximum is None or HomeAutomationDeviceNumberValue.check_value_type_conformity(maximum):
                if minimum is None or maximum is None or minimum <= maximum:
                    limitsAreConform = True

        return limitsAreConform

    ###Properties###
    @property
    def homeAutomationDeviceNumberValueUnit(self):
        return self._homeAutomationDeviceNumberValueUnit

    @homeAutomationDeviceNumberValueUnit.setter
    def homeAutomationDeviceNumberValueUnit(self, value):
        if self.readOnly == False:
            if value == "" or self.check_name_conformity(value):
                self._homeAutomationDeviceNumberValueUnit = value
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceNumberValueUnit must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceNumberValueMinimum(self):
        return self._homeAutomationDeviceNumberValueMinimum

    @homeAutomationDeviceNumberValueMinimum.setter
    def homeAutomationDeviceNumberValueMinimum(self, value):
        if self.readOnly == False:
            if self.check_limits_conformity(value, self.homeAutomationDeviceNumberValueMaximum):
                self._homeAutomationDeviceNumberValueMinimum = value
                self.cancel_impossible_request()
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceNumberValueMinimum must be a number or None, and can not be bigger than the maximum")
        else:
            raise PermissionError("readOnly class")

    @property
    def homeAutomationDeviceNumberValueMaximum(self):
        return self._homeAutomationDeviceNumberValueMaximum

    @homeAutomationDeviceNumberValueMaximum.setter
    def homeAutomationDeviceNumberValueMaximum(self, value):
        if self.readOnly == False:
            if self.check_limits_conformity(self.homeAutomationDeviceNumberValueMinimum, value):
                self._homeAutomationDeviceNumberValueMaximum = value
                self.cancel_impossible_request()
                self.update_update_informations()
            else:
                raise TypeError("homeAutomationDeviceNumberValueMaximum must be a number or None, and can not be smaller than the minimum")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_homeAutomationDeviceNumberValueUnit_conformity(self):
        """
            method used for check the homeAutomationDeviceNumberValueUnit attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceNumberValueUnitIsConform = False

        if self.homeAutomationDeviceNumberValueUnit == "" or self.check_name_conformity(self.homeAutomationDeviceNumberValueUnit):
            homeAutomationDeviceNumberValueUnitIsConform = True

        return homeAutomationDeviceNumberValueUnitIsConform

    def check_homeAutomationDeviceNumberValueMinimum_conformity(self):
        """
            method used for check the homeAutomationDeviceNumberValueMinimum attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceNumberValueMinimumIsConform = False

        if self.check_limits_conformity(self.homeAutomationDeviceNumberValueMinimum, self.homeAutomationDeviceNumberValueMaximum):
            homeAutomationDeviceNumberValueMinimumIsConform = True

        return homeAutomationDeviceNumberValueMinimumIsConform

    def check_homeAutomationDeviceNumberValueMaximum_conformity(self):
        """
            method used for check the homeAutomationDeviceNumberValueMaximum attribute conformity

                return:
                    bool
        """
        homeAutomationDeviceNumberValueMaximumIsConform = False

        if self.check_limits_conformity(self.homeAutomationDeviceNumberValueMinimum, self.homeAutomationDeviceNumberValueMaximum):
            homeAutomationDeviceNumberValueMaximumIsConform = True

        return homeAutomationDeviceNumberValueMaximumIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        # the limits before the mother: it checks the value asked, which depends on them
        if (self.check_homeAutomationDeviceNumberValueUnit_conformity()
                and self.check_homeAutomationDeviceNumberValueMinimum_conformity()
                and self.check_homeAutomationDeviceNumberValueMaximum_conformity()):
            if HomeAutomationDeviceValue.check_attributes_conformity(self):
                attributesAreConform = True

        return attributesAreConform

    def check_value_conformity(self, value):
        """
            method used for check if the device accepts a value: its type, the choices, then the limits

                return:
                    bool
        """
        valueIsConform = False

        if HomeAutomationDeviceValue.check_value_conformity(self, value):
            if self.homeAutomationDeviceNumberValueMinimum is None or value >= self.homeAutomationDeviceNumberValueMinimum:
                if self.homeAutomationDeviceNumberValueMaximum is None or value <= self.homeAutomationDeviceNumberValueMaximum:
                    valueIsConform = True

        return valueIsConform

    """limits methods"""
    def set_limits(self, minimum, maximum):
        """
            method used for change the minimum and the maximum together (None: no limit)
            (one after the other, the new minimum could be refused because of the old maximum)

                return:
                    bool (False if the class is locked or if the limits are not conform)
        """
        success = False

        if self.readOnly == False:
            if self.check_limits_conformity(minimum, maximum):
                self._homeAutomationDeviceNumberValueMinimum = minimum
                self._homeAutomationDeviceNumberValueMaximum = maximum
                self.cancel_impossible_request()
                self.update_update_informations()
                success = True

        return success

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
                if "homeAutomationDeviceNumberValueUnit" in updateData.keys():
                    self.homeAutomationDeviceNumberValueUnit = updateData["homeAutomationDeviceNumberValueUnit"]
                    success = True

                # together: the new minimum could be refused because of the old maximum
                if "homeAutomationDeviceNumberValueMinimum" in updateData.keys() or "homeAutomationDeviceNumberValueMaximum" in updateData.keys():
                    minimum = updateData.get("homeAutomationDeviceNumberValueMinimum", self.homeAutomationDeviceNumberValueMinimum)
                    maximum = updateData.get("homeAutomationDeviceNumberValueMaximum", self.homeAutomationDeviceNumberValueMaximum)

                    if self.set_limits(minimum, maximum) == False:
                        raise TypeError("homeAutomationDeviceNumberValueMinimum and homeAutomationDeviceNumberValueMaximum must be numbers or None, the minimum can not be bigger than the maximum")

                    success = True

                # the mother updates its own attributes
                if HomeAutomationDeviceValue.update(self, updateData):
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
            superData = HomeAutomationDeviceValue.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'homeAutomationDeviceNumberValueUnit': self.homeAutomationDeviceNumberValueUnit,
                    'homeAutomationDeviceNumberValueMinimum': self.homeAutomationDeviceNumberValueMinimum,
                    'homeAutomationDeviceNumberValueMaximum': self.homeAutomationDeviceNumberValueMaximum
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
                    self.homeAutomationDeviceNumberValueUnit = data['homeAutomationDeviceNumberValueUnit']

                    # before the mother: the value asked depends on the limits
                    if self.set_limits(data['homeAutomationDeviceNumberValueMinimum'], data['homeAutomationDeviceNumberValueMaximum']) == False:
                        raise TypeError("limits of the value are not conform")

                    if HomeAutomationDeviceValue.from_dict(self, data):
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
            return (f"{HomeAutomationDeviceValue.__str__(self)}\
                homeAutomationDeviceNumberValueUnit: {self.homeAutomationDeviceNumberValueUnit}\n\
                homeAutomationDeviceNumberValueMinimum: {self.homeAutomationDeviceNumberValueMinimum}\n\
                homeAutomationDeviceNumberValueMaximum: {self.homeAutomationDeviceNumberValueMaximum}\n")
        else:
            return NOT_CONFORM_TEXT
