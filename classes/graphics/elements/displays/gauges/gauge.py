"""core imports"""
from classes.graphics.elements.displays.graphicDisplay import *

"""basic values"""
BASIC_DESCRIPTION = "instance of gauge"
BASIC_CLASS_DESCRIPTION = "class mother of the gauges"

class Gauge(GraphicDisplay):
    """
        class mother of the gauges: a value between a minimum and a maximum:

            displayText is the name of the value (example: "Processor")
            the color changes when the value is high if gaugeHasLevels is True, see get_level_color of the GraphicTheme

            heritage:
                MainClass
                GraphicElement
                GraphicDisplay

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

                elementName: str
                elementArea: list
                elementColumns: int
                elementRows: int
                elementIsVisible: bool
                elementIsEnabled: bool
                displayText: str
                gaugeValue: float
                gaugeMinimum: float
                gaugeMaximum: float
                gaugeUnit: str
                gaugeColor: str
                gaugeHasLevels: bool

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

                gauge informations:
                    gaugeValue: value shown (float)
                    gaugeMinimum: smallest value (float)
                    gaugeMaximum: biggest value (float)
                    gaugeUnit: unit written after the value (str)
                    gaugeColor: color of the gauge (str)
                    gaugeHasLevels: allow to change the color when the value is high (example: usage of a disk) (bool)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    displayText: text shown by the element (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Gauge)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Gauge)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Gauge)

                check methods:
                    check_gaugeValue_conformity: method used for check the gaugeValue attribute conformity (return: bool)
                    check_gaugeMinimum_conformity: method used for check the gaugeMinimum attribute conformity (return: bool)
                    check_gaugeMaximum_conformity: method used for check the gaugeMaximum attribute conformity (return: bool)
                    check_gaugeUnit_conformity: method used for check the gaugeUnit attribute conformity (return: bool)
                    check_gaugeColor_conformity: method used for check the gaugeColor attribute conformity (return: bool)
                    check_gaugeHasLevels_conformity: method used for check the gaugeHasLevels attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                value methods:
                    get_percentage: method used for get the place of the value between the minimum and the maximum (return: float (from 0 to 100, 0 if the maximum is not bigger than the minimum))
                    get_value_text: method used for get the value with its unit, without useless decimal (return: str)
                    get_value_color: method used for get the color of the gauge now (return: str)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, gaugeValue: float = 0, gaugeMinimum: float = 0, gaugeMaximum: float = 100, gaugeUnit: str = "%", gaugeColor: str = "accent", gaugeHasLevels: bool = False, displayText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "Gauge", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Gauge", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicDisplay.__init__(self,
                                    displayText=displayText,
                                    elementName=elementName,
                                    elementArea=elementArea,
                                    elementColumns=elementColumns,
                                    elementRows=elementRows,
                                    elementIsVisible=elementIsVisible,
                                    elementIsEnabled=elementIsEnabled,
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

            if QtTool.check_number_conformity(gaugeValue):
                if QtTool.check_number_conformity(gaugeMinimum):
                    if QtTool.check_number_conformity(gaugeMaximum):
                        if self.check_attribute_type_conformity(gaugeUnit, str):
                            if GraphicElement.check_color_name_conformity(gaugeColor):
                                if self.check_attribute_type_conformity(gaugeHasLevels, bool):
                                    self._gaugeValue = gaugeValue
                                    self._gaugeMinimum = gaugeMinimum
                                    self._gaugeMaximum = gaugeMaximum
                                    self._gaugeUnit = gaugeUnit
                                    self._gaugeColor = gaugeColor
                                    self._gaugeHasLevels = gaugeHasLevels
                                else:
                                    raise TypeError("gaugeHasLevels must be bool")
                            else:
                                raise TypeError("gaugeColor must be the name of a color of the theme or #rrggbb")
                        else:
                            raise TypeError("gaugeUnit must be str")
                    else:
                        raise TypeError("gaugeMaximum must be a number")
                else:
                    raise TypeError("gaugeMinimum must be a number")
            else:
                raise TypeError("gaugeValue must be a number")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def gaugeValue(self):
        return self._gaugeValue

    @gaugeValue.setter
    def gaugeValue(self, value):
        if self.readOnly == False:
            if QtTool.check_number_conformity(value):
                self._gaugeValue = value
                self.update_update_informations()
            else:
                raise TypeError("gaugeValue must be a number")
        else:
            raise PermissionError("readOnly class")

    @property
    def gaugeMinimum(self):
        return self._gaugeMinimum

    @gaugeMinimum.setter
    def gaugeMinimum(self, value):
        if self.readOnly == False:
            if QtTool.check_number_conformity(value):
                self._gaugeMinimum = value
                self.update_update_informations()
            else:
                raise TypeError("gaugeMinimum must be a number")
        else:
            raise PermissionError("readOnly class")

    @property
    def gaugeMaximum(self):
        return self._gaugeMaximum

    @gaugeMaximum.setter
    def gaugeMaximum(self, value):
        if self.readOnly == False:
            if QtTool.check_number_conformity(value):
                self._gaugeMaximum = value
                self.update_update_informations()
            else:
                raise TypeError("gaugeMaximum must be a number")
        else:
            raise PermissionError("readOnly class")

    @property
    def gaugeUnit(self):
        return self._gaugeUnit

    @gaugeUnit.setter
    def gaugeUnit(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._gaugeUnit = value
                self.update_update_informations()
            else:
                raise TypeError("gaugeUnit must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def gaugeColor(self):
        return self._gaugeColor

    @gaugeColor.setter
    def gaugeColor(self, value):
        if self.readOnly == False:
            if GraphicElement.check_color_name_conformity(value):
                self._gaugeColor = value
                self.update_update_informations()
            else:
                raise TypeError("gaugeColor must be the name of a color of the theme or #rrggbb")
        else:
            raise PermissionError("readOnly class")

    @property
    def gaugeHasLevels(self):
        return self._gaugeHasLevels

    @gaugeHasLevels.setter
    def gaugeHasLevels(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._gaugeHasLevels = value
                self.update_update_informations()
            else:
                raise TypeError("gaugeHasLevels must be bool")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_gaugeValue_conformity(self):
        """
            method used for check the gaugeValue attribute conformity

                return:
                    bool
        """
        gaugeValueIsConform = False

        if QtTool.check_number_conformity(self.gaugeValue):
            gaugeValueIsConform = True

        return gaugeValueIsConform

    def check_gaugeMinimum_conformity(self):
        """
            method used for check the gaugeMinimum attribute conformity

                return:
                    bool
        """
        gaugeMinimumIsConform = False

        if QtTool.check_number_conformity(self.gaugeMinimum):
            gaugeMinimumIsConform = True

        return gaugeMinimumIsConform

    def check_gaugeMaximum_conformity(self):
        """
            method used for check the gaugeMaximum attribute conformity

                return:
                    bool
        """
        gaugeMaximumIsConform = False

        if QtTool.check_number_conformity(self.gaugeMaximum):
            gaugeMaximumIsConform = True

        return gaugeMaximumIsConform

    def check_gaugeUnit_conformity(self):
        """
            method used for check the gaugeUnit attribute conformity

                return:
                    bool
        """
        gaugeUnitIsConform = False

        if self.check_attribute_type_conformity(self.gaugeUnit, str):
            gaugeUnitIsConform = True

        return gaugeUnitIsConform

    def check_gaugeColor_conformity(self):
        """
            method used for check the gaugeColor attribute conformity

                return:
                    bool
        """
        gaugeColorIsConform = False

        if GraphicElement.check_color_name_conformity(self.gaugeColor):
            gaugeColorIsConform = True

        return gaugeColorIsConform

    def check_gaugeHasLevels_conformity(self):
        """
            method used for check the gaugeHasLevels attribute conformity

                return:
                    bool
        """
        gaugeHasLevelsIsConform = False

        if self.check_attribute_type_conformity(self.gaugeHasLevels, bool):
            gaugeHasLevelsIsConform = True

        return gaugeHasLevelsIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicDisplay.check_attributes_conformity(self):
            if all([self.check_gaugeValue_conformity(),
                    self.check_gaugeMinimum_conformity(),
                    self.check_gaugeMaximum_conformity(),
                    self.check_gaugeUnit_conformity(),
                    self.check_gaugeColor_conformity(),
                    self.check_gaugeHasLevels_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """value methods"""
    def get_percentage(self):
        """
            method used for get the place of the value between the minimum and the maximum

                return:
                    float (from 0 to 100, 0 if the maximum is not bigger than the minimum)
        """
        percentage = 0.0

        if self.gaugeMaximum > self.gaugeMinimum:
            percentage = (self.gaugeValue - self.gaugeMinimum) / (self.gaugeMaximum - self.gaugeMinimum) * 100

        return min(100.0, max(0.0, percentage))

    def get_value_text(self):
        """
            method used for get the value with its unit, without useless decimal

                return:
                    str
        """
        value = round(self.gaugeValue, 1)

        if value == int(value):
            value = int(value)

        return f"{value} {self.gaugeUnit}".strip()

    def get_value_color(self):
        """
            method used for get the color of the gauge now

                return:
                    str
        """
        color = self.gaugeColor
        levelColor = GraphicElement.get_graphic_theme().get_level_color(self.get_percentage())

        # below the warning level, the gauge keeps its own color
        if self.gaugeHasLevels and levelColor != GraphicElement.get_graphic_theme().get_color("accent"):
            color = levelColor

        return color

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
                for key in ["gaugeValue", "gaugeMinimum", "gaugeMaximum", "gaugeUnit", "gaugeColor", "gaugeHasLevels"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicDisplay.update(self, updateData):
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
            superData = GraphicDisplay.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'gaugeValue': self.gaugeValue,
                    'gaugeMinimum': self.gaugeMinimum,
                    'gaugeMaximum': self.gaugeMaximum,
                    'gaugeUnit': self.gaugeUnit,
                    'gaugeColor': self.gaugeColor,
                    'gaugeHasLevels': self.gaugeHasLevels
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
                    self.gaugeValue = data['gaugeValue']
                    self.gaugeMinimum = data['gaugeMinimum']
                    self.gaugeMaximum = data['gaugeMaximum']
                    self.gaugeUnit = data['gaugeUnit']
                    self.gaugeColor = data['gaugeColor']
                    self.gaugeHasLevels = data['gaugeHasLevels']

                    if GraphicDisplay.from_dict(self, data):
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
            return (f"{GraphicDisplay.__str__(self)}\
                gaugeValue: {self.gaugeValue}\n\
                gaugeMinimum: {self.gaugeMinimum}\n\
                gaugeMaximum: {self.gaugeMaximum}\n\
                gaugeUnit: {self.gaugeUnit}\n\
                gaugeColor: {self.gaugeColor}\n\
                gaugeHasLevels: {self.gaugeHasLevels}\n")
        else:
            return NOT_CONFORM_TEXT
