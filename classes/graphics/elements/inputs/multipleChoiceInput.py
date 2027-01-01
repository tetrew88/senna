"""core imports"""
from classes.graphics.elements.inputs.choiceInput import *

"""basic values"""
BASIC_DESCRIPTION = "instance of multiple choice input"
BASIC_CLASS_DESCRIPTION = "list where the user chooses several values with the finger"

class MultipleChoiceInput(ChoiceInput):
    """
        list where the user chooses several values with the finger:

            each choice is a line, a second touch leaves it
            the changeMethod receives the list of the chosen values, in the order of the choices
            the element takes the number of rows that its choices need in a container with columns

            example of use:
                choices = [{"value": "a", "name": "1. Turn on the lamp"}, {"value": "b", "name": "2. Wait 5 s"}]
                choiceInput = MultipleChoiceInput(elementName="actions", inputChoices=choices, readOnly=False)
                choiceInput.set_change_method(lambda values: print(values))

            heritage:
                MainClass
                GraphicElement
                GraphicInput
                ChoiceInput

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
                choiceValue: bool, int, float or str
                inputChoices: list
                chosenValues: list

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

                multiple choice input informations:
                    chosenValues: values chosen by the user, a value which is not in the choices is ignored (list)
                    choiceValue: value of the last touched choice (bool, int, float or str (None: nothing was touched))
                    inputChoices: choices proposed to the user, example: [{"value": 0, "name": "Off"}, {"value": 1, "name": "Blinking"}] (list(dict))
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    inputText: text which explains the element to the user (str)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: MultipleChoiceInput)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: MultipleChoiceInput)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: MultipleChoiceInput)

                check methods:
                    check_values_conformity: method used for check if something is a list of values, all different (return: bool)
                    check_chosenValues_conformity: method used for check the chosenValues attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                choice methods:
                    is_chosen: method used for know if a choice is chosen, it has then the main color (return: bool)
                    choose_value: method used for choose a value, or leave it if it was already chosen, and give all the chosen values to the program (return: bool (False if it is not one of the choices))
                    choose_values: method used for choose several values, the others are left, and give them to the program (return: bool (False if one of them is not one of the choices))

                place methods:
                    get_columns_count: method used for know how many choices are on a row: always one, the order is read from top to bottom (return: int)

                widget methods:
                    get_change_value: method used by a widget for get the values to send to the program of the application (return: list)
                    receive_change: method used by a widget when the user changed the element in another program (return: bool (False if the values are refused))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # the lines are read as a text
    choiceAlignment = "left"

    def __init__(self, chosenValues: list = None, choiceValue=None, inputChoices: list = None, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "MultipleChoiceInput", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "MultipleChoiceInput", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ChoiceInput.__init__(self,
                                 choiceValue=choiceValue,
                                 inputChoices=inputChoices,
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

            # None: a list written in the parameters would be shared by all the instances
            if chosenValues is None:
                chosenValues = []

            if MultipleChoiceInput.check_values_conformity(chosenValues):
                self._chosenValues = chosenValues.copy()
            else:
                raise TypeError("chosenValues must be a list of different values: bool, int, float or str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def chosenValues(self):
        # copy: the list can not be modified from the outside
        return self._chosenValues.copy()

    @chosenValues.setter
    def chosenValues(self, value):
        if self.readOnly == False:
            if MultipleChoiceInput.check_values_conformity(value):
                self._chosenValues = value.copy()
                self.update_update_informations()
            else:
                raise TypeError("chosenValues must be a list of different values: bool, int, float or str")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    @staticmethod
    def check_values_conformity(values: list):
        """
            method used for check if something is a list of values, all different

                return:
                    bool
        """
        valuesAreConform = False

        # a list of choices has the same rules
        if MultipleChoiceInput.check_attribute_type_conformity(values, list):
            valuesAreConform = ChoiceInput.check_choices_conformity([{"value": value, "name": ""} for value in values])

        return valuesAreConform

    def check_chosenValues_conformity(self):
        """
            method used for check the chosenValues attribute conformity

                return:
                    bool
        """
        chosenValuesIsConform = False

        if MultipleChoiceInput.check_values_conformity(self._chosenValues):
            chosenValuesIsConform = True

        return chosenValuesIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ChoiceInput.check_attributes_conformity(self):
            if all([self.check_chosenValues_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """choice methods"""
    def is_chosen(self, value):
        """
            method used for know if a choice is chosen, it has then the main color

                return:
                    bool
        """
        return any(ChoiceInput.compare_values(value, chosenValue) for chosenValue in self._chosenValues)

    def choose_value(self, value):
        """
            method used for choose a value, or leave it if it was already chosen, and give all the chosen values to the program

                return:
                    bool (False if it is not one of the choices)
        """
        success = False

        if self.readOnly == False and self.have_choice(value):
            self.choiceValue = value
            values = []

            # only the touched choice changes
            for choice in self._inputChoices:
                if self.is_chosen(choice["value"]) != ChoiceInput.compare_values(choice["value"], value):
                    values.append(choice["value"])

            success = self.choose_values(values)

        return success

    def choose_values(self, values: list):
        """
            method used for choose several values, the others are left, and give them to the program

                return:
                    bool (False if one of them is not one of the choices)
        """
        success = False

        if self.readOnly == False and MultipleChoiceInput.check_values_conformity(values):
            if all(self.have_choice(value) for value in values):
                self.chosenValues = values
                self.give_change(self.chosenValues)
                success = True

        return success

    """place methods"""
    def get_columns_count(self, width):
        """
            method used for know how many choices are on a row: always one, the order is read from top to bottom

                return:
                    int
        """
        return 1

    """widget methods"""
    def get_change_value(self):
        """
            method used by a widget for get the values to send to the program of the application

                return:
                    list
        """
        return self.chosenValues

    def receive_change(self, value):
        """
            method used by a widget when the user changed the element in another program

                return:
                    bool (False if the values are refused)
        """
        return self.choose_values(value)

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
                for key in ["chosenValues"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if ChoiceInput.update(self, updateData):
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
            superData = ChoiceInput.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'chosenValues': self.chosenValues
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
                    self.chosenValues = data['chosenValues']

                    if ChoiceInput.from_dict(self, data):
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
            return (f"{ChoiceInput.__str__(self)}\
                chosenValues: {self.chosenValues}\n")
        else:
            return NOT_CONFORM_TEXT
