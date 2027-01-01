"""extra import"""
import math

"""core imports"""
from globalValues import DEVICE_EDITOR_BUTTON_WIDTH
from globalValues import DEVICE_EDITOR_FIELD_HEIGHT
from globalValues import DEVICE_EDITOR_MAX_STEPS
from globalValues import DEVICE_EDITOR_PALETTE_HEIGHT
from globalValues import DEVICE_EDITOR_ROW_HEIGHT
from globalValues import DEVICE_EDITOR_SEND_WIDTH
from globalValues import DEVICE_EDITOR_SWITCH_WIDTH
from globalValues import DEVICE_EDITOR_TEXTS
from globalValues import DEVICE_EDITOR_WORDS
from globalValues import GRAPHIC_LINE_HEIGHT
from globalValues import GRAPHIC_PICKER_COLOR
from globalValues import GRAPHIC_TEXT_MAX_LENGTH
from classes.graphics.elements.containers.graphicContainer import *
from classes.graphics.elements.inputs.buttons.switchButton import SwitchButton
from classes.graphics.elements.inputs.choiceInput import ChoiceInput
from classes.graphics.elements.inputs.colorPicker import ColorPicker
from classes.graphics.elements.inputs.slider import Slider
from classes.graphics.elements.inputs.textInputs.numberInput import NumberInput
from classes.graphics.elements.inputs.textInputs.passwordInput import PasswordInput
from classes.graphics.elements.inputs.textInputs.textInput import TextInput
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceBooleanValue import HomeAutomationDeviceBooleanValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceColorValue import HomeAutomationDeviceColorValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceNumberValue import HomeAutomationDeviceNumberValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceTextValue import HomeAutomationDeviceTextValue
from classes.homeAutomation.homeAutomationDevices.homeAutomationDeviceValues.homeAutomationDeviceValue import HomeAutomationDeviceValue

"""basic values"""
BASIC_DESCRIPTION = "instance of home automation device value editor"
BASIC_CLASS_DESCRIPTION = "line which shows a value of a device, with the element which changes it"

class HomeAutomationDeviceValueEditor(GraphicContainer):
    """
        line which shows a value of a device, with the element which changes it:

            on or off: SwitchButton
            list of choices: ChoiceInput
            color: ColorPicker
            number: Slider with two buttons, or NumberInput if the limits are unknown or too far
            text: TextInput, PasswordInput for a secret value
            value which is only read: its content

            example of use (only the brightness of a lamp):
                editor = HomeAutomationDeviceValueEditor(elementName="brightness", readOnly=False)
                editor.set_request_method(lambda key, content: manager.request_value(lamp.uuid, key, content))
                editor.show_value(lamp.get_value("brightness"))

            the order is only sent when the finger leaves the element, or with the button of a field: never during the movement
            the content asked is shown as long as the device did not confirm it
            a mod can choose another element for a value: see get_control_name and create_control

            (see HomeAutomationDeviceEditor for show all the values of a device)

            heritage:
                MainClass
                GraphicElement
                GraphicContainer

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
                containerColumns: int
                containerSpacing: int
                containerColumnWidth: int
                containerRowHeight: int
                containerMaximumRowHeight: int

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

                value editor informations:
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    containerColumns: number of columns, 0 if the elements choose their own place (int)
                    containerSpacing: space between the elements, in pixels (int)
                    containerColumnWidth: smallest width of a column in pixels: on a small screen, the container uses fewer columns (0: always containerColumns) (int)
                    containerRowHeight: smallest height of a row in pixels: on a small screen, the content of a window is then higher than the screen, the finger scrolls it (0: no limit) (int)
                    containerMaximumRowHeight: biggest height of a row in pixels: on a big screen, the elements stay at the top in place of being stretched (0: no limit) (int)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: HomeAutomationDeviceValueEditor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: HomeAutomationDeviceValueEditor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: HomeAutomationDeviceValueEditor)

                texts methods:
                    get_text: method used for get a text shown to the user, a daughter can write it again (example: other language) (return: str)
                    get_word: method used for get the text of a word written by the core or by a protocol (example: "brightness") (return: str (the word itself if it has no text))
                    get_value_name: method used for get the name of the value for the user (return: str)
                    get_content_text: method used for write a content of the value for the user (example: "50 %") (return: str ("" for a color: the palette shows it))
                    get_number_text: method used for write a number without useless decimals (return: str (example: "21.5", "20" for 20.0))
                    get_state_text: method used for write what the user must know about the value, on the right of its name (return: str ("" if its element already shows everything))

                value methods:
                    set_request_method: method used for choose the method called when the user changes the value, it receives the key and the new content (return: bool (False if the value is not a method))
                    show_value: method used for choose the value shown, and for show its new content: call it again at each change (return: bool (True if the elements are not the same: the container must place them again))
                    get_device_value: method used for get the value shown (return: HomeAutomationDeviceValue (None if nothing is shown))
                    get_content: method used for get the content to show: the one asked by the user as long as the device did not confirm it (return: bool, int, float or str (None if it is unknown or secret))
                    get_value_description: method used for know if the elements must be created again: another kind of value, other choices, other limits... (return: list)

                number methods:
                    get_step: method used for know how precise is the choice of a number: 1 if the device only speaks about integers, 0.1 or 0.01 for a temperature... (return: int or float)
                    has_slider: method used for know if a finger can choose the number: the two limits are known, and there are not too many steps between them (return: bool)
                    round_number: method used for put a number of the slider on a step, between the limits (return: int or float)
                    move_number: method called by the buttons - and +: the number moves of one step, then it is sent (return: bool (False if the order is refused))

                controls methods:
                    get_control_name: method used for choose the element which changes a value, a mod can write it again (return: str (name of a class of element, "" if the value is only read))
                    create_control: method used for create the element which changes the value, a mod can write it again (return: GraphicInput)
                    create_controls: method used for create the name of the value, its state, and the element which changes it (return: None)
                    update_controls: method used for show the content of the value, except in the element used by the user (return: None)
                    show_content: method used for put a content in the element which changes the value (return: None)
                    change_element: method used for change an attribute of an element only if it is different: a useless change would draw it again (return: bool (True if the element changed))
                    get_own_name: method used for write the name of an element of the line: it is different in each line (return: str)
                    get_own_element: method used for get an element of the line: "name", "state", "control", "less", "more" or "send" (return: GraphicElement (None if the line does not have it))
                    get_control: method used for get the element which changes the value (return: GraphicInput (None if the value is only read))

                request methods:
                    start_choice: method called when the finger arrives on the element: nothing is sent before its departure (return: None)
                    end_choice: method called when the finger leaves the element: the last content chosen is sent (return: None)
                    is_touched: method used for know if the finger is on the element (return: bool)
                    receive_content: method called by the element when the user changes it (return: None)
                    send_new_content: method used for send the last content chosen by the user, one time (return: bool (False if there is nothing to send or if the order is refused))
                    send_text: method called by the button of a field: its text is sent (return: bool (False if the order is refused))
                    send_content: method used for give a content to the program, if the value accepts it (return: bool (False if the order is refused))

                place methods:
                    get_lines_heights: method used for know the height of the line of the name, and the height of the element under it (return: tuple (in pixels, 0: the element is on the line of the name))
                    get_rows_count: method used by a container for know how many rows the line needs (return: int (never less than elementRows))
                    place_elements: method used for place the name on the left, the state on the right and the element under them (return: None)
    """

    # value shown and method of the program, never saved: the value can be secret
    _deviceValue = None
    _requestMethod = None
    _canBeChanged = True

    # state of the elements, never saved: what they show, what the user is choosing, answer of the program
    _shownDescription = None
    _shownText = ""
    _isTouched = False
    _hasNewContent = False
    _newContent = None
    _isRefused = False

    def __init__(self, containerColumns: int = 0, containerSpacing: int = 12, containerColumnWidth: int = 0, containerRowHeight: int = 0, containerMaximumRowHeight: int = 0, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "HomeAutomationDeviceValueEditor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "HomeAutomationDeviceValueEditor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            GraphicContainer.__init__(self,
                                      containerColumns=containerColumns,
                                      containerSpacing=containerSpacing,
                                      containerColumnWidth=containerColumnWidth,
                                      containerRowHeight=containerRowHeight,
                                      containerMaximumRowHeight=containerMaximumRowHeight,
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
        except Exception as error:
            raise error

    ###methods###
    """texts methods"""
    @staticmethod
    def get_text(name: str, *values):
        """
            method used for get a text shown to the user, a daughter can write it again (example: other language)
            (values: put in place of the {} of the text)

                return:
                    str
        """
        return DEVICE_EDITOR_TEXTS[name].format(*values)

    @staticmethod
    def get_word(word: str):
        """
            method used for get the text of a word written by the core or by a protocol (example: "brightness")

                return:
                    str (the word itself if it has no text)
        """
        return DEVICE_EDITOR_WORDS.get(word, word)

    def get_value_name(self):
        """
            method used for get the name of the value for the user

                return:
                    str
        """
        return self.get_word(self._deviceValue.homeAutomationDeviceValueName or self._deviceValue.homeAutomationDeviceValueKey)

    def get_content_text(self, content):
        """
            method used for write a content of the value for the user (example: "50 %")

                return:
                    str ("" for a color: the palette shows it)
        """
        value = self._deviceValue
        choiceName = ""

        # a choice which is not in the list anymore has no name
        if content is not None:
            choiceName = value.get_choice_name(content)

        if value.homeAutomationDeviceValueIsSecret:
            text = self.get_text("hidden")
        elif content is None:
            text = self.get_text("unknown")
        elif choiceName != "":
            text = self.get_word(choiceName)
        elif content is True:
            text = self.get_text("on")
        elif content is False:
            text = self.get_text("off")
        elif isinstance(value, HomeAutomationDeviceColorValue) and self.get_control() is not None:
            text = ""
        elif type(content) in (int, float):
            text = self.get_number_text(content)

            if isinstance(value, HomeAutomationDeviceNumberValue):
                text = f"{text} {value.homeAutomationDeviceNumberValueUnit}".strip()
        else:
            text = content

        return text

    @staticmethod
    def get_number_text(number: float):
        """
            method used for write a number without useless decimals

                return:
                    str (example: "21.5", "20" for 20.0)
        """
        text = str(number)

        if type(number) is float:
            text = f"{number:.3f}".rstrip("0").rstrip(".")

        return text

    def get_state_text(self):
        """
            method used for write what the user must know about the value, on the right of its name

                return:
                    str ("" if its element already shows everything)
        """
        content = self.get_content()
        control = self.get_control()
        text = ""

        if self._isRefused:
            text = self.get_text("refused")
        elif self._hasNewContent:
            text = self.get_content_text(self._newContent)
        elif self._deviceValue.is_waiting():
            text = self.get_text("waiting", self.get_content_text(content)).strip()
        elif control is None or isinstance(control, (Slider, PasswordInput)):
            text = self.get_content_text(content)
        elif isinstance(control, NumberInput):
            text = self._deviceValue.homeAutomationDeviceNumberValueUnit
        elif content is None and isinstance(control, TextInput) == False and self._deviceValue.homeAutomationDeviceValueIsReadable:
            text = self.get_content_text(content)

        return text

    """value methods"""
    def set_request_method(self, requestMethod):
        """
            method used for choose the method called when the user changes the value, it receives the key and the new content
            (it returns False if the order is refused; None: nothing is called, all the orders are refused)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if requestMethod is None or callable(requestMethod):
            self._requestMethod = requestMethod
            success = True

        return success

    def show_value(self, deviceValue: HomeAutomationDeviceValue, canBeChanged: bool = True):
        """
            method used for choose the value shown, and for show its new content: call it again at each change
            (what the user is writing or choosing is never replaced)
                - canBeChanged: False if the device can not receive an order now

                return:
                    bool (True if the elements are not the same: the container must place them again)
        """
        isDifferent = False

        if self.readOnly == False and self.check_attribute_type_conformity(deviceValue, HomeAutomationDeviceValue):
            self._deviceValue = deviceValue
            self._canBeChanged = canBeChanged and deviceValue.readOnly == False
            description = self.get_value_description()

            if description != self._shownDescription:
                self._shownDescription = description
                self.create_controls()
                isDifferent = True

            self.update_controls()

        return isDifferent

    def get_device_value(self):
        """
            method used for get the value shown

                return:
                    HomeAutomationDeviceValue (None if nothing is shown)
        """
        return self._deviceValue

    def get_content(self):
        """
            method used for get the content to show: the one asked by the user as long as the device did not confirm it

                return:
                    bool, int, float or str (None if it is unknown or secret)
        """
        content = self._deviceValue.homeAutomationDeviceValueConfirmed

        if self._deviceValue.is_waiting():
            content = self._deviceValue.homeAutomationDeviceValueRequested

        if self._deviceValue.homeAutomationDeviceValueIsSecret:
            content = None

        return content

    def get_value_description(self):
        """
            method used for know if the elements must be created again: another kind of value, other choices, other limits...

                return:
                    list
        """
        value = self._deviceValue
        description = [self.get_control_name(value), self.get_value_name(), value.homeAutomationDeviceValueChoices]

        if isinstance(value, HomeAutomationDeviceNumberValue):
            description += [value.homeAutomationDeviceNumberValueMinimum, value.homeAutomationDeviceNumberValueMaximum, self.get_step()]
        elif isinstance(value, HomeAutomationDeviceTextValue):
            description.append(value.homeAutomationDeviceTextValueMaximumLength)

        return description

    """number methods"""
    def get_step(self):
        """
            method used for know how precise is the choice of a number: 1 if the device only speaks about integers, 0.1 or 0.01 for a temperature...

                return:
                    int or float
        """
        value = self._deviceValue
        minimum = value.homeAutomationDeviceNumberValueMinimum
        maximum = value.homeAutomationDeviceNumberValueMaximum
        step = 1

        if float in (type(minimum), type(maximum), type(value.homeAutomationDeviceValueConfirmed)):
            # without limits, nothing says if the number is small
            if minimum is not None and maximum is not None and maximum - minimum <= 1:
                step = 0.01
            else:
                step = 0.1

        return step

    def has_slider(self, value: HomeAutomationDeviceNumberValue):
        """
            method used for know if a finger can choose the number: the two limits are known, and there are not too many steps between them

                return:
                    bool
        """
        minimum = value.homeAutomationDeviceNumberValueMinimum
        maximum = value.homeAutomationDeviceNumberValueMaximum
        isPossible = False

        if QtTool.check_number_conformity(minimum) and QtTool.check_number_conformity(maximum):
            isPossible = minimum < maximum and (maximum - minimum) / self.get_step() <= DEVICE_EDITOR_MAX_STEPS

        return isPossible

    def round_number(self, number: float):
        """
            method used for put a number of the slider on a step, between the limits

                return:
                    int or float
        """
        step = self.get_step()
        number = round(number / step) * step
        number = min(self._deviceValue.homeAutomationDeviceNumberValueMaximum, max(self._deviceValue.homeAutomationDeviceNumberValueMinimum, number))

        # python writes 0.1 * 3 = 0.30000000000000004
        if step != 1:
            number = round(number, 2)

        return number

    def move_number(self, stepsCount: int):
        """
            method called by the buttons - and +: the number moves of one step, then it is sent

                return:
                    bool (False if the order is refused)
        """
        control = self.get_control()
        control.sliderValue = self.round_number(control.sliderValue + stepsCount * self.get_step())

        return self.send_content(control.sliderValue)

    """controls methods"""
    def get_control_name(self, value: HomeAutomationDeviceValue):
        """
            method used for choose the element which changes a value, a mod can write it again

                return:
                    str (name of a class of element, "" if the value is only read)
        """
        content = value.homeAutomationDeviceValueConfirmed
        name = "TextInput"

        if value.homeAutomationDeviceValueIsWritable == False:
            name = ""
        elif value.homeAutomationDeviceValueChoices != []:
            name = "ChoiceInput"
        elif isinstance(value, HomeAutomationDeviceBooleanValue) or type(content) is bool:
            name = "SwitchButton"

            # the position of a switch would show the secret
            if value.homeAutomationDeviceValueIsSecret:
                name = "ChoiceInput"
        elif isinstance(value, HomeAutomationDeviceColorValue):
            name = "ColorPicker"
        elif value.homeAutomationDeviceValueIsSecret:
            name = "PasswordInput"
        elif isinstance(value, HomeAutomationDeviceNumberValue):
            name = "NumberInput"

            if self.has_slider(value):
                name = "Slider"

        return name

    def create_control(self, controlName: str, name: str):
        """
            method used for create the element which changes the value, a mod can write it again
                - controlName: name of its class, see get_control_name
                - name: name of the element

                return:
                    GraphicInput
        """
        value = self._deviceValue
        controlClass = GraphicElement.get_element_class(controlName)

        if controlName == "ChoiceInput":
            choices = [{"value": choice["value"], "name": self.get_word(choice["name"])} for choice in value.homeAutomationDeviceValueChoices]

            # secret value which is only on or off
            if choices == []:
                choices = [{"value": True, "name": self.get_text("on")}, {"value": False, "name": self.get_text("off")}]

            control = controlClass(elementName=name, inputChoices=choices, readOnly=False)
        elif controlName == "Slider":
            control = controlClass(elementName=name, sliderMinimum=value.homeAutomationDeviceNumberValueMinimum, sliderMaximum=value.homeAutomationDeviceNumberValueMaximum, readOnly=False)
        elif controlName == "NumberInput":
            limits = {}

            # the field refuses itself a number out of the known limits
            if QtTool.check_number_conformity(value.homeAutomationDeviceNumberValueMinimum):
                limits["numberMinimum"] = value.homeAutomationDeviceNumberValueMinimum

            if QtTool.check_number_conformity(value.homeAutomationDeviceNumberValueMaximum):
                limits["numberMaximum"] = value.homeAutomationDeviceNumberValueMaximum

            control = controlClass(elementName=name, readOnly=False, **limits)
        elif controlName in ["TextInput", "PasswordInput"]:
            maximumLength = GRAPHIC_TEXT_MAX_LENGTH

            if isinstance(value, HomeAutomationDeviceTextValue):
                maximumLength = max(1, value.homeAutomationDeviceTextValueMaximumLength)

            control = controlClass(elementName=name, inputMaxLength=maximumLength, readOnly=False)
        elif controlName == "ColorPicker":
            # the brightness of a light is another value, with its own slider
            control = controlClass(elementName=name, pickerHasBrightness=False, readOnly=False)
        else:
            control = controlClass(elementName=name, readOnly=False)

        return control

    def create_controls(self):
        """
            method used for create the name of the value, its state, and the element which changes it

                return:
                    None
        """
        controlName = self.get_control_name(self._deviceValue)
        labelClass = GraphicElement.get_element_class("Label")
        buttonClass = GraphicElement.get_element_class("Button")
        elements = [labelClass(elementName=self.get_own_name("name"), displayText=self.get_value_name(), readOnly=False),
                    labelClass(elementName=self.get_own_name("state"), labelAlignment="right", labelColor="quietText", readOnly=False)]
        self._shownText = ""
        self._isTouched = False
        self._hasNewContent = False
        self._isRefused = False

        if controlName != "":
            control = self.create_control(controlName, self.get_own_name("control"))
            control.set_change_method(self.receive_content)
            control.set_gesture_method(TOUCH_PRESS, self.start_choice)
            control.set_gesture_method(TOUCH_RELEASE, self.end_choice)
            elements.append(control)

            if isinstance(control, Slider):
                for name, text, stepsCount in [("less", "\u2212", -1), ("more", "+", 1)]:
                    button = buttonClass(elementName=self.get_own_name(name), inputText=text, readOnly=False)
                    button.set_change_method(lambda buttonName, stepsCount=stepsCount: self.move_number(stepsCount))
                    elements.append(button)
            elif isinstance(control, TextInput):
                button = buttonClass(elementName=self.get_own_name("send"), inputText=self.get_text("send"), readOnly=False)
                button.set_change_method(lambda buttonName: self.send_text())
                elements.append(button)

        self.replace_elements(elements)

    def update_controls(self):
        """
            method used for show the content of the value, except in the element used by the user
            (an element is only drawn again if something changes)

                return:
                    None
        """
        control = self.get_control()
        stateColor = "quietText"

        if self._isRefused:
            stateColor = "error"
        elif self._hasNewContent or self._deviceValue.is_waiting():
            stateColor = "accent"

        # a longer state takes more place on the right of the name
        if self.change_element(self.get_own_element("state"), "displayText", self.get_state_text()):
            self.place_elements()

        self.change_element(self.get_own_element("state"), "labelColor", stateColor)

        if control is not None:
            for name in ["control", "less", "more", "send"]:
                self.change_element(self.get_own_element(name), "elementIsEnabled", self._canBeChanged)

            if self._hasNewContent == False and self.is_touched() == False:
                self.show_content(control, self.get_content())

    def show_content(self, control: GraphicElement, content):
        """
            method used for put a content in the element which changes the value
            (None: the content is unknown or secret)

                return:
                    None
        """
        if isinstance(control, TextInput):
            text = ""

            if content is not None:
                text = str(content)

                if type(content) in (int, float):
                    text = self.get_number_text(content)

            # what the user is writing stays in the field
            if control.inputValue == self._shownText:
                self.change_element(control, "inputValue", text)
                self._shownText = text
        elif isinstance(control, SwitchButton):
            self.change_element(control, "switchIsOn", content is True)
        elif isinstance(control, ChoiceInput):
            self.change_element(control, "choiceValue", content)
        elif isinstance(control, ColorPicker):
            if QtTool.check_color_conformity(content) == False:
                content = GRAPHIC_PICKER_COLOR

            self.change_element(control, "pickerColor", content)
        elif isinstance(control, Slider):
            # the device can give a number out of its limits
            if QtTool.check_number_conformity(content) == False:
                content = control.sliderMinimum

            self.change_element(control, "sliderValue", content)

    @staticmethod
    def change_element(element: GraphicElement, attributeName: str, value):
        """
            method used for change an attribute of an element only if it is different: a useless change would draw it again

                return:
                    bool (True if the element changed)
        """
        isChanged = False

        if element is not None and (getattr(element, attributeName) != value or type(getattr(element, attributeName)) is not type(value)):
            setattr(element, attributeName, value)
            isChanged = True

        return isChanged

    def get_own_name(self, name: str):
        """
            method used for write the name of an element of the line: it is different in each line

                return:
                    str
        """
        return f"{self.elementName}:{name}"

    def get_own_element(self, name: str):
        """
            method used for get an element of the line: "name", "state", "control", "less", "more" or "send"

                return:
                    GraphicElement (None if the line does not have it)
        """
        return self.get_elements().get(self.get_own_name(name))

    def get_control(self):
        """
            method used for get the element which changes the value

                return:
                    GraphicInput (None if the value is only read)
        """
        return self.get_own_element("control")

    """request methods"""
    def start_choice(self, control: GraphicElement):
        """
            method called when the finger arrives on the element: nothing is sent before its departure

                return:
                    None
        """
        self._isTouched = True

    def end_choice(self, control: GraphicElement):
        """
            method called when the finger leaves the element: the last content chosen is sent

                return:
                    None
        """
        self._isTouched = False
        self.send_new_content()

    def is_touched(self):
        """
            method used for know if the finger is on the element

                return:
                    bool
        """
        # an element hidden under the finger never receives the end of the touch
        return self._isTouched and QtTool.is_widget_visible(self.get_widget())

    def receive_content(self, content):
        """
            method called by the element when the user changes it
            (without finger, in the widget of another program, the content is sent immediately)

                return:
                    None
        """
        self._isRefused = False

        # a text is sent by its button
        if isinstance(self.get_control(), TextInput) == False:
            if isinstance(self.get_control(), Slider):
                content = self.round_number(content)

            self._hasNewContent = True
            self._newContent = content

            if self.is_touched() == False:
                self.send_new_content()

        self.update_controls()

    def send_new_content(self):
        """
            method used for send the last content chosen by the user, one time

                return:
                    bool (False if there is nothing to send or if the order is refused)
        """
        success = False

        if self._hasNewContent:
            self._hasNewContent = False
            success = self.send_content(self._newContent)

        return success

    def send_text(self):
        """
            method called by the button of a field: its text is sent
            (a refused text stays in the field: the user can correct it)

                return:
                    bool (False if the order is refused)
        """
        control = self.get_control()
        content = control.inputValue

        if isinstance(self._deviceValue, HomeAutomationDeviceNumberValue) or type(self._deviceValue.homeAutomationDeviceValueConfirmed) in (int, float):
            content = NumberInput.read_number(content)

            # a device which speaks about integers can refuse 5.0
            if content is not None and content == int(content):
                content = int(content)

        success = self.send_content(content)

        # from now the content of the device replaces the text
        if success:
            self._shownText = control.inputValue
            self.update_controls()

        return success

    def send_content(self, content):
        """
            method used for give a content to the program, if the value accepts it

                return:
                    bool (False if the order is refused)
        """
        answers = []

        if self._canBeChanged and self._requestMethod is not None and self._deviceValue.check_request_conformity(content):
            # an error of the program never stops the window: there is no answer, the order is refused
            QtTool.execute_method(lambda: answers.append(self._requestMethod(self._deviceValue.homeAutomationDeviceValueKey, content)))

        success = answers != [] and answers[0] is not False
        self._isRefused = success == False
        self.update_controls()

        return success

    """place methods"""
    def get_lines_heights(self, width):
        """
            method used for know the height of the line of the name, and the height of the element under it

                return:
                    tuple (in pixels, 0: the element is on the line of the name)
        """
        control = self.get_control()
        nameHeight = GraphicElement.scale(GRAPHIC_LINE_HEIGHT)
        controlHeight = GraphicElement.scale(DEVICE_EDITOR_ROW_HEIGHT)

        if control is None or isinstance(control, SwitchButton):
            nameHeight = GraphicElement.scale(DEVICE_EDITOR_ROW_HEIGHT)
            controlHeight = 0
        elif isinstance(control, ChoiceInput):
            controlHeight = control.get_needed_height(width)
        elif isinstance(control, ColorPicker):
            controlHeight = GraphicElement.scale(DEVICE_EDITOR_PALETTE_HEIGHT)
        elif isinstance(control, TextInput):
            controlHeight = GraphicElement.scale(DEVICE_EDITOR_FIELD_HEIGHT)

        return nameHeight, controlHeight

    def get_rows_count(self, width, rowHeight):
        """
            method used by a container for know how many rows the line needs

                return:
                    int (never less than elementRows)
        """
        rowsCount = self.elementRows

        if rowHeight > 0:
            rowsCount = max(rowsCount, math.ceil(sum(self.get_lines_heights(width)) / rowHeight))

        return rowsCount

    def place_elements(self):
        """
            method used for place the name on the left, the state on the right and the element under them

                return:
                    None
        """
        control = self.get_control()

        if self._widget is not None and self.get_own_element("name") is not None:
            width, height = self.get_content_size()
            nameHeight, controlHeight = self.get_lines_heights(width)
            space = GraphicElement.scale(self.containerSpacing) / 2
            stateWidth = width

            # a switch is on the line of the name
            if isinstance(control, SwitchButton):
                switchWidth = min(width, GraphicElement.scale(DEVICE_EDITOR_SWITCH_WIDTH))
                stateWidth = max(0, width - switchWidth - space)
                control.move_widget((width - switchWidth, 0, switchWidth, nameHeight))
            elif control is not None:
                controlHeight = max(0, min(controlHeight, height - nameHeight))
                left = 0
                controlWidth = width

                if self.get_own_element("less") is not None:
                    buttonWidth = min(width / 4, GraphicElement.scale(DEVICE_EDITOR_BUTTON_WIDTH))
                    left = buttonWidth + space
                    controlWidth = width - 2 * left
                    self.get_own_element("less").move_widget((0, nameHeight, buttonWidth, controlHeight))
                    self.get_own_element("more").move_widget((width - buttonWidth, nameHeight, buttonWidth, controlHeight))
                elif self.get_own_element("send") is not None:
                    buttonWidth = min(width / 2, GraphicElement.scale(DEVICE_EDITOR_SEND_WIDTH))
                    controlWidth = width - buttonWidth - space
                    self.get_own_element("send").move_widget((width - buttonWidth, nameHeight, buttonWidth, controlHeight))

                control.move_widget((left, nameHeight, max(0, controlWidth), controlHeight))

            # the name keeps the place that the state does not need
            stateTextWidth = min(stateWidth / 2, QtTool.get_text_size(self.get_own_element("state").displayText, GraphicElement.get_theme_size("text"), GraphicElement.get_graphic_theme().get_font_families("text"))[0] + space)
            self.get_own_element("name").move_widget((0, 0, max(0, stateWidth - stateTextWidth), nameHeight))
            self.get_own_element("state").move_widget((stateWidth - stateTextWidth, 0, stateTextWidth, nameHeight))
