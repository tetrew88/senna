"""core imports"""
from globalValues import MAX_GRAPHIC_SIZE
from classes.graphics.elements.inputs.textInputs.textInput import *

"""basic values"""
BASIC_DESCRIPTION = "instance of number input"
BASIC_CLASS_DESCRIPTION = "field where the user writes a number"

class NumberInput(TextInput):
    """
        field where the user writes a number, with a comma or a point:

            the changeMethod receives the number, and nothing if the text is not a number between the minimum and the maximum: the border is then red

            heritage:
                MainClass
                GraphicElement
                GraphicInput
                TextInput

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
                inputText: str
                inputValue: str
                inputMaxLength: int
                numberMinimum: float
                numberMaximum: float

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

                number input informations:
                    numberMinimum: smallest number accepted (float)
                    numberMaximum: biggest number accepted (float)
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    inputText: text which explains the element to the user (str)
                    inputValue: text written in the field (str)
                    inputMaxLength: maximum number of characters (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NumberInput)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NumberInput)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NumberInput)

                check methods:
                    check_numberMinimum_conformity: method used for check the numberMinimum attribute conformity (return: bool)
                    check_numberMaximum_conformity: method used for check the numberMaximum attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                input methods:
                    check_input: method used for know if a text is an accepted number, an empty field has no error (return: bool)
                    get_input: method used for get the number written by the user (return: float (None if the field is empty or if the number is not accepted))
                    read_number: method used for read a number in a text (return: float (None if the text is not a number))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # the keyboard of a touch screen shows the digits
    isNumber = True

    def __init__(self, numberMinimum: float = -MAX_GRAPHIC_SIZE, numberMaximum: float = MAX_GRAPHIC_SIZE, inputValue: str = "", inputMaxLength: int = GRAPHIC_TEXT_MAX_LENGTH, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "NumberInput", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NumberInput", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            TextInput.__init__(self,
                               inputValue=inputValue,
                               inputMaxLength=inputMaxLength,
                               inputText=inputText,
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

            if QtTool.check_number_conformity(numberMinimum):
                if QtTool.check_number_conformity(numberMaximum):
                    self._numberMinimum = numberMinimum
                    self._numberMaximum = numberMaximum
                else:
                    raise TypeError("numberMaximum must be a number")
            else:
                raise TypeError("numberMinimum must be a number")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def numberMinimum(self):
        return self._numberMinimum

    @numberMinimum.setter
    def numberMinimum(self, value):
        if self.readOnly == False:
            if QtTool.check_number_conformity(value):
                self._numberMinimum = value
                self.update_update_informations()
            else:
                raise TypeError("numberMinimum must be a number")
        else:
            raise PermissionError("readOnly class")

    @property
    def numberMaximum(self):
        return self._numberMaximum

    @numberMaximum.setter
    def numberMaximum(self, value):
        if self.readOnly == False:
            if QtTool.check_number_conformity(value):
                self._numberMaximum = value
                self.update_update_informations()
            else:
                raise TypeError("numberMaximum must be a number")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_numberMinimum_conformity(self):
        """
            method used for check the numberMinimum attribute conformity

                return:
                    bool
        """
        numberMinimumIsConform = False

        if QtTool.check_number_conformity(self.numberMinimum):
            numberMinimumIsConform = True

        return numberMinimumIsConform

    def check_numberMaximum_conformity(self):
        """
            method used for check the numberMaximum attribute conformity

                return:
                    bool
        """
        numberMaximumIsConform = False

        if QtTool.check_number_conformity(self.numberMaximum):
            numberMaximumIsConform = True

        return numberMaximumIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if TextInput.check_attributes_conformity(self):
            if all([self.check_numberMinimum_conformity(),
                    self.check_numberMaximum_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """input methods"""
    def check_input(self, text: str):
        """
            method used for know if a text is an accepted number, an empty field has no error

                return:
                    bool
        """
        number = NumberInput.read_number(text)

        return text.strip() == "" or (number is not None and self.numberMinimum <= number <= self.numberMaximum)

    def get_input(self):
        """
            method used for get the number written by the user

                return:
                    float (None if the field is empty or if the number is not accepted)
        """
        number = None

        if self.check_input(self.inputValue):
            number = NumberInput.read_number(self.inputValue)

        return number

    @staticmethod
    def read_number(text: str):
        """
            method used for read a number in a text

                return:
                    float (None if the text is not a number)
        """
        number = None

        try:
            number = float(text.replace(",", "."))

            # "nan" and "inf" are numbers for python
            if QtTool.check_number_conformity(number) == False:
                number = None
        except ValueError:
            number = None

        return number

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
                for key in ["numberMinimum", "numberMaximum"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if TextInput.update(self, updateData):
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
            superData = TextInput.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'numberMinimum': self.numberMinimum,
                    'numberMaximum': self.numberMaximum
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
                    self.numberMinimum = data['numberMinimum']
                    self.numberMaximum = data['numberMaximum']

                    if TextInput.from_dict(self, data):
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
            return (f"{TextInput.__str__(self)}\
                numberMinimum: {self.numberMinimum}\n\
                numberMaximum: {self.numberMaximum}\n")
        else:
            return NOT_CONFORM_TEXT
