"""extra import"""
import copy
import math

"""core imports"""
from globalValues import GRAPHIC_BUTTON_RADIUS
from globalValues import GRAPHIC_CHOICE_HEIGHT
from globalValues import GRAPHIC_CHOICE_MAX_COUNT
from globalValues import GRAPHIC_CHOICE_SPACE
from globalValues import GRAPHIC_CHOICE_WIDTH
from classes.graphics.elements.inputs.graphicInput import *

"""basic values"""
BASIC_DESCRIPTION = "instance of choice input"
BASIC_CLASS_DESCRIPTION = "list where the user chooses one value with the finger"

class ChoiceInput(GraphicInput):
    """
        list where the user chooses one value with the finger:

            each choice is a small button, the chosen one has the main color
            the changeMethod receives the value of the choice, not its name
            the element takes the number of rows that its choices need in a container with columns

            example of use:
                choices = [{"value": 0, "name": "Off"}, {"value": 1, "name": "Blinking"}]
                choiceInput = ChoiceInput(elementName="mode", inputChoices=choices, choiceValue=0, readOnly=False)
                choiceInput.set_change_method(lambda value: print(value))

            heritage:
                MainClass
                GraphicElement
                GraphicInput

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

                choice input informations:
                    choiceValue: value of the chosen choice, a value which is not in the choices shows no choice (bool, int, float or str (None: nothing is chosen))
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ChoiceInput)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ChoiceInput)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ChoiceInput)

                check methods:
                    check_choice_value_conformity: method used for check if something can be the value of a choice (static) (return: bool)
                    check_choices_conformity: method used for check if a value is a list of choices, all different (static) (return: bool)
                    compare_values: method used for know if two values are the same, True is not 1 (static) (return: bool)
                    check_choiceValue_conformity: method used for check the choiceValue attribute conformity (return: bool)
                    check_inputChoices_conformity: method used for check the inputChoices attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                choice methods:
                    have_choice: method used for know if a value is one of the choices (return: bool)
                    is_chosen: method used for know if a choice has the main color (return: bool)
                    choose_value: method used for choose a value, and give it to the program (return: bool (False if it is not one of the choices))

                place methods:
                    get_columns_count: method used for know how many choices are on a row (return: int)
                    get_needed_height: method used for know the height needed by all the choices (return: float (in pixels))
                    get_rows_count: method used by a container for know how many rows the choices need (return: int (never less than elementRows))
                    get_places: method used for calculate the place of each choice (return: list of [left, top, width, height])

                parts methods:
                    create_parts: method used for create the background, the border and the text of each choice (return: None)
                    place_parts: method used for place the choices, the chosen one has the main color (return: None)

                widget methods:
                    get_change_value: method used by a widget for get the value to send to the program of the application (return: bool, int, float or str)
                    receive_change: method used by a widget when the user changed the element in another program (return: bool (False if the value is refused))

                touch methods:
                    on_tap: method called after a short touch: the choice under the finger is chosen (return: None)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    # place of the texts in the buttons, a daughter can change it
    choiceAlignment = "center"

    def __init__(self, choiceValue=None, inputChoices: list = None, inputText: str = "", elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "ChoiceInput", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ChoiceInput", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            GraphicInput.__init__(self,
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
            if inputChoices is None:
                inputChoices = []

            if ChoiceInput.check_choice_value_conformity(choiceValue):
                if ChoiceInput.check_choices_conformity(inputChoices):
                    self._choiceValue = choiceValue
                    self._inputChoices = copy.deepcopy(inputChoices)
                else:
                    raise TypeError("inputChoices must be a list of different choices: {'value': ..., 'name': ...}")
            else:
                raise TypeError("choiceValue must be None, bool, int, float or str")

        except Exception as error:
            raise error

    ###Properties###
    @property
    def choiceValue(self):
        return self._choiceValue

    @choiceValue.setter
    def choiceValue(self, value):
        if self.readOnly == False:
            if ChoiceInput.check_choice_value_conformity(value):
                self._choiceValue = value
                self.update_update_informations()
            else:
                raise TypeError("choiceValue must be None, bool, int, float or str")
        else:
            raise PermissionError("readOnly class")

    @property
    def inputChoices(self):
        # copy: the list can not be modified from the outside
        return copy.deepcopy(self._inputChoices)

    @inputChoices.setter
    def inputChoices(self, value):
        if self.readOnly == False:
            if ChoiceInput.check_choices_conformity(value):
                self._inputChoices = copy.deepcopy(value)
                # some parts by choice: they are created again at the next drawing
                self._parts = None
                self.update_update_informations()
            else:
                raise TypeError("inputChoices must be a list of different choices: {'value': ..., 'name': ...}")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    @staticmethod
    def check_choice_value_conformity(value):
        """
            method used for check if something can be the value of a choice
            (None: nothing is chosen)

                return:
                    bool
        """
        return value is None or type(value) in (bool, int, str) or (type(value) is float and math.isfinite(value))

    @staticmethod
    def check_choices_conformity(choices: list):
        """
            method used for check if a value is a list of choices, all different

                return:
                    bool
        """
        choicesAreConform = False
        values = []

        if ChoiceInput.check_attribute_type_conformity(choices, list) and len(choices) <= GRAPHIC_CHOICE_MAX_COUNT:
            choicesAreConform = True

            # only one bad choice is enough for refuse the list
            for choice in choices:
                if (ChoiceInput.check_attribute_type_conformity(choice, dict)
                        and choice.keys() == {"value", "name"}
                        and choice["value"] is not None
                        and ChoiceInput.check_choice_value_conformity(choice["value"])
                        and ChoiceInput.check_attribute_type_conformity(choice["name"], str)
                        and any(ChoiceInput.compare_values(choice["value"], value) for value in values) == False):
                    values.append(choice["value"])
                else:
                    choicesAreConform = False
                    break

        return choicesAreConform

    @staticmethod
    def compare_values(firstValue, secondValue):
        """
            method used for know if two values are the same
            (for python True == 1: here they are different)

                return:
                    bool
        """
        return firstValue == secondValue and (type(firstValue) is bool) == (type(secondValue) is bool)

    def check_choiceValue_conformity(self):
        """
            method used for check the choiceValue attribute conformity

                return:
                    bool
        """
        choiceValueIsConform = False

        if ChoiceInput.check_choice_value_conformity(self.choiceValue):
            choiceValueIsConform = True

        return choiceValueIsConform

    def check_inputChoices_conformity(self):
        """
            method used for check the inputChoices attribute conformity

                return:
                    bool
        """
        inputChoicesIsConform = False

        if ChoiceInput.check_choices_conformity(self._inputChoices):
            inputChoicesIsConform = True

        return inputChoicesIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if GraphicInput.check_attributes_conformity(self):
            if all([self.check_choiceValue_conformity(),
                    self.check_inputChoices_conformity()]):
                attributesAreConform = True

        return attributesAreConform

    """choice methods"""
    def have_choice(self, value):
        """
            method used for know if a value is one of the choices

                return:
                    bool
        """
        return any(ChoiceInput.compare_values(choice["value"], value) for choice in self._inputChoices)

    def is_chosen(self, value):
        """
            method used for know if a choice has the main color

                return:
                    bool
        """
        return ChoiceInput.compare_values(value, self.choiceValue)

    def choose_value(self, value):
        """
            method used for choose a value, and give it to the program
            (the value already chosen is given too: a slow device can have lost the first order)

                return:
                    bool (False if it is not one of the choices)
        """
        success = False

        if self.readOnly == False and self.have_choice(value):
            self.choiceValue = value
            self.give_change(value)
            success = True

        return success

    """place methods"""
    def get_columns_count(self, width):
        """
            method used for know how many choices are on a row: as many as possible, never more than the number of choices

                return:
                    int
        """
        space = GraphicElement.scale(GRAPHIC_CHOICE_SPACE)
        columnsCount = int((width + space) // (GraphicElement.scale(GRAPHIC_CHOICE_WIDTH) + space))

        return max(1, min(columnsCount, len(self._inputChoices)))

    def get_needed_height(self, width):
        """
            method used for know the height needed by all the choices

                return:
                    float (in pixels)
        """
        space = GraphicElement.scale(GRAPHIC_CHOICE_SPACE)
        linesCount = math.ceil(len(self._inputChoices) / self.get_columns_count(width))

        return max(0, linesCount * (GraphicElement.scale(GRAPHIC_CHOICE_HEIGHT) + space) - space)

    def get_rows_count(self, width, rowHeight):
        """
            method used by a container for know how many rows the choices need

                return:
                    int (never less than elementRows)
        """
        rowsCount = self.elementRows

        if rowHeight > 0:
            rowsCount = max(rowsCount, math.ceil(self.get_needed_height(width) / rowHeight))

        return rowsCount

    def get_places(self, width, height):
        """
            method used for calculate the place of each choice
            (not enough height: the choices become less high, until all of them are visible)

                return:
                    list of [left, top, width, height]
        """
        places = []
        columnsCount = self.get_columns_count(width)
        linesCount = math.ceil(len(self._inputChoices) / columnsCount)

        if linesCount > 0:
            space = min(GraphicElement.scale(GRAPHIC_CHOICE_SPACE), width / 10, height / (4 * linesCount))
            choiceWidth = (width + space) / columnsCount - space
            choiceHeight = min(GraphicElement.scale(GRAPHIC_CHOICE_HEIGHT), (height + space) / linesCount - space)

            for number in range(len(self._inputChoices)):
                line, column = divmod(number, columnsCount)
                places.append([column * (choiceWidth + space), line * (choiceHeight + space), choiceWidth, choiceHeight])

        return places

    """parts methods"""
    def create_parts(self):
        """
            method used for create the background, the border and the text of each choice

                return:
                    None
        """
        for number in range(len(self._inputChoices)):
            self.add_part(f"background{number}", "BackgroundPart")
            self.add_part(f"border{number}", "BorderPart")
            self.add_part(f"text{number}", "TextPart", partAlignment=self.choiceAlignment)

    def place_parts(self, width, height):
        """
            method used for place the choices, the chosen one has the main color

                return:
                    None
        """
        radius = min(GraphicElement.get_theme_size("radius"), GraphicElement.scale(GRAPHIC_BUTTON_RADIUS))

        for number, (left, top, choiceWidth, choiceHeight) in enumerate(self.get_places(width, height)):
            choice = self._inputChoices[number]
            backgroundColor = "track"
            textColor = "text"

            if self.is_chosen(choice["value"]):
                backgroundColor = "accent"
                textColor = "accentText"

            self.get_part(f"background{number}").update({"elementArea": [left, top, choiceWidth, choiceHeight], "partColor": backgroundColor, "partRadius": radius})
            self.get_part(f"border{number}").update({"elementArea": [left, top, choiceWidth, choiceHeight], "partRadius": radius})
            self.get_part(f"text{number}").update({"elementArea": [left + 8, top, max(0, choiceWidth - 16), choiceHeight], "partText": choice["name"], "partColor": textColor})

    """widget methods"""
    def get_change_value(self):
        """
            method used by a widget for get the value to send to the program of the application

                return:
                    bool, int, float or str (None: nothing is chosen)
        """
        return self.choiceValue

    def receive_change(self, value):
        """
            method used by a widget when the user changed the element in another program

                return:
                    bool (False if the value is refused)
        """
        return self.choose_value(value)

    """touch methods"""
    def on_tap(self, point: tuple):
        """
            method called after a short touch: the choice under the finger is chosen

                return:
                    None
        """
        for number, (left, top, width, height) in enumerate(self.get_places(*QtTool.get_widget_size(self.get_widget()))):
            if left <= point[0] <= left + width and top <= point[1] <= top + height:
                self.choose_value(self._inputChoices[number]["value"])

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
                for key in ["inputChoices", "choiceValue"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if GraphicInput.update(self, updateData):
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
            superData = GraphicInput.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'choiceValue': self.choiceValue,
                    'inputChoices': self.inputChoices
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
                    self.choiceValue = data['choiceValue']
                    self.inputChoices = data['inputChoices']

                    if GraphicInput.from_dict(self, data):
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
            return (f"{GraphicInput.__str__(self)}\
                choiceValue: {self.choiceValue}\n\
                inputChoices: {self.inputChoices}\n")
        else:
            return NOT_CONFORM_TEXT
