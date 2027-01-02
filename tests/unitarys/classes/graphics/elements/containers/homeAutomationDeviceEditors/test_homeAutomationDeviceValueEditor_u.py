"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.homeAutomationDeviceEditors.homeAutomationDeviceValueEditor import *
from tests.commons.testHelpers.testDeviceEditors import *
from tests.commons.commonElementTests_u import *

class Test_homeAutomationDeviceValueEditor_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueEditor

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                control of each value
                secret values
                steps
                numbers
                texts
                state
                show value
                same elements
                send content
                request method
                fields
                rows count
                small line
                words
    """

    coreClass = HomeAutomationDeviceValueEditor

    def show(self, value, answer=True, **values):
        """
            method used for show a value, the requests are kept in self.requests
        """
        self.requests = []
        self.instance = self.create(**values)
        self.instance.set_request_method(lambda key, content: self.requests.append((key, content)) or answer)
        assert self.instance.show_value(value) == True

        return self.instance.get_control()

    def get_state(self):
        return self.instance.get_own_element("state").displayText

    def test_control_of_each_value(self):
        for value, name in [(create_value(HomeAutomationDeviceBooleanValue, "on", True), "SwitchButton"),
                            (create_value(HomeAutomationDeviceValue, "on", True), "SwitchButton"),
                            (create_value(HomeAutomationDeviceChoiceValue, "mode", 1, homeAutomationDeviceValueChoices=MODES), "ChoiceInput"),
                            (create_value(HomeAutomationDeviceColorValue, "color", "#ff8800"), "ColorPicker"),
                            (create_number("brightness", 50, 0, 100), "Slider"),
                            (create_number("fade", 50, 0, DEVICE_EDITOR_MAX_STEPS + 1), "NumberInput"),
                            (create_number("fade", 50.5, 0, 101), "NumberInput"),
                            (create_number("huge", 50, 0, 10 ** 12), "NumberInput"),
                            (create_number("fixed", 50, 50, 50), "NumberInput"),
                            (create_number("free", 50), "NumberInput"),
                            (create_value(HomeAutomationDeviceTextValue, "name", "a"), "TextInput"),
                            (create_value(HomeAutomationDeviceValue, "name", "a"), "TextInput"),
                            (create_value(HomeAutomationDeviceTextValue, "code", "a", isSecret=True), "PasswordInput"),
                            (create_number("code", 1234, 0, 10, isSecret=True), "PasswordInput"),
                            (create_value(HomeAutomationDeviceBooleanValue, "alarm", True, isSecret=True), "ChoiceInput")]:
            assert type(self.show(value)).__name__ == name, name

        # the value is only read
        assert self.show(create_number("power", 5, isWritable=False)) is None

        # the limits are given to the field
        control = self.show(create_number("fade", 50, -5, 60000))
        assert (control.numberMinimum, control.numberMaximum) == (-5, 60000)
        control = self.show(create_value(HomeAutomationDeviceTextValue, "name", "a", homeAutomationDeviceTextValueMaximumLength=8))
        assert control.inputMaxLength == 8

    def test_secret_values(self):
        for value in [create_value(HomeAutomationDeviceTextValue, "code", SECRET_CODE, isSecret=True),
                      create_value(HomeAutomationDeviceTextValue, "code", SECRET_CODE, isSecret=True, isWritable=False)]:
            self.show(value)
            assert self.instance.get_content() is None
            assert self.get_state() == DEVICE_EDITOR_TEXTS["hidden"]

        # the chosen button would show the secret
        control = self.show(create_value(HomeAutomationDeviceBooleanValue, "alarm", True, isSecret=True))
        assert (control.choiceValue, [choice["value"] for choice in control.inputChoices]) == (None, [True, False])

    def test_steps(self):
        for value, step in [(create_number("a", 5, 0, 10), 1), (create_number("a", 5.0, 0, 10), 0.1), (create_number("a", None, 5.0, 30), 0.1), (create_number("a", 0.5, 0, 1), 0.01), (create_number("a", 0.5), 0.1)]:
            self.show(value)
            assert self.instance.get_step() == step

        self.show(create_number("a", 21.5, 5, 30))
        assert [self.instance.round_number(number) for number in [20.04, 20.3001, 100, -5]] == [20, 20.3, 30, 5]
        self.show(create_number("a", 21, 5, 30))
        assert [(number, type(number)) for number in [self.instance.round_number(20.4)]] == [(20, int)]

    def test_numbers(self):
        assert [HomeAutomationDeviceValueEditor.get_number_text(number) for number in [20, 1234567, 20.0, 21.5, 0.1 + 0.2, -3.25]] == ["20", "1234567", "20", "21.5", "0.3", "-3.25"]

    def test_texts(self):
        self.show(create_value(HomeAutomationDeviceValue, "text", "a", isWritable=False, homeAutomationDeviceValueChoices=[{"value": "a", "name": "short press"}]))
        assert [self.instance.get_content_text(content) for content in ["a", "b", True, False, None, 5]] == ["Appui court", "b", "oui", "non", "inconnu", "5"]
        self.show(create_number("power", 7.5, unit="W", isWritable=False))
        assert self.get_state() == "7.5 W"

        # a color which is only read is written, the palette shows the other ones
        self.show(create_value(HomeAutomationDeviceColorValue, "color", "#ff8800", isWritable=False))
        assert self.get_state() == "#ff8800"
        self.show(create_value(HomeAutomationDeviceColorValue, "color", "#ff8800"))
        assert self.get_state() == ""

    def test_state(self):
        value = create_number("brightness", 50, 0, 100, "%")
        self.show(value)
        assert self.get_state() == "50 %"
        value.request_value(80)
        assert self.instance.show_value(value) == False
        assert (self.get_state(), self.instance.get_control().sliderValue, self.instance.get_own_element("state").labelColor) == ("80 % (demand\u00e9)", 80, "accent")
        value.confirm_value(80)
        self.instance.show_value(value)
        assert (self.get_state(), self.instance.get_own_element("state").labelColor) == ("80 %", "quietText")

        # the unit of a field, and a content which is not known
        self.show(create_number("fade", 300, 0, 60000, "ms"))
        assert self.get_state() == "ms"
        self.show(create_value(HomeAutomationDeviceBooleanValue, "on"))
        assert self.get_state() == "inconnu"
        self.show(create_value(HomeAutomationDeviceBooleanValue, "on", homeAutomationDeviceValueIsReadable=False))
        assert self.get_state() == ""

    def test_show_value(self):
        for value in [None, 5, "on"]:
            assert self.instance.show_value(value) == False

        assert self.instance.get_device_value() is None
        value = create_value(HomeAutomationDeviceBooleanValue, "on", True)
        assert self.coreClass().show_value(value) == False
        control = self.show(value)
        assert self.instance.get_device_value() is value
        assert (control.switchIsOn, control.elementIsEnabled) == (True, True)

        # the device does not answer, or its value is locked
        self.instance.show_value(value, False)
        assert control.elementIsEnabled == False
        self.instance.show_value(value)
        assert control.elementIsEnabled == True
        value.readOnly = True
        self.instance.show_value(value)
        assert control.elementIsEnabled == False

        # contents which are not known, or out of the limits
        assert self.show(create_number("a", None, 5, 30)).sliderValue == 5
        assert self.show(create_number("a", 50, 5, 30)).sliderValue == 50
        assert self.show(create_value(HomeAutomationDeviceColorValue, "color")).pickerColor == GRAPHIC_PICKER_COLOR
        assert self.show(create_value(HomeAutomationDeviceChoiceValue, "mode", homeAutomationDeviceValueChoices=MODES)).choiceValue is None
        assert self.show(create_value(HomeAutomationDeviceTextValue, "name")).inputValue == ""

    def test_same_elements(self):
        # only what changed is drawn again
        value = create_number("brightness", 50, 0, 100, "%")
        control = self.show(value)
        versions = [element.instanceVersion for element in self.instance.get_elements().values()]
        assert self.instance.show_value(value) == False
        assert [element.instanceVersion for element in self.instance.get_elements().values()] == versions
        assert self.instance.get_control() is control

        # new limits, new name, new choices, new length: other elements
        value.set_limits(0, 50)
        assert self.instance.show_value(value) == True
        assert self.instance.get_control() is not control
        value.homeAutomationDeviceValueName = "Light"
        assert self.instance.show_value(value) == True
        assert self.instance.get_own_element("name").displayText == "Light"
        assert self.instance.show_value(create_value(HomeAutomationDeviceTextValue, "name", "a")) == True
        assert self.instance.show_value(create_value(HomeAutomationDeviceTextValue, "name", "a", homeAutomationDeviceTextValueMaximumLength=5)) == True

    def test_send_content(self):
        control = self.show(create_value(HomeAutomationDeviceBooleanValue, "on", False))
        # in the widget of another program, there is no finger: the content is sent immediately
        assert control.receive_change(True) == True
        assert self.requests == [("on", True)]
        assert self.instance.send_new_content() == False

        # without request, the content of the device comes back: nothing was noted in its value
        assert control.switchIsOn == False

        # the content is not possible: the program is not called
        control = self.show(create_number("brightness", 50, 0, 100))
        assert self.instance.send_content(500) == False
        assert (self.requests, self.get_state()) == ([], "refus\u00e9")
        control.receive_change(60.4)
        assert (self.requests, self.get_state()) == ([("brightness", 60)], "50")

        # buttons - and +
        self.instance.get_own_element("more").receive_change(None)
        self.instance.get_own_element("less").receive_change(None)
        assert self.requests[1:] == [("brightness", 51), ("brightness", 49)]

    def test_request_method(self):
        value = create_value(HomeAutomationDeviceBooleanValue, "on", False)
        assert self.instance.set_request_method("method") == False
        assert self.instance.set_request_method(None) == True
        self.instance.show_value(value)
        assert self.instance.send_content(True) == False

        # None is not a refusal: the method of the program has no answer
        for answer, success in [(True, True), (None, True), (False, False)]:
            self.instance.set_request_method(lambda key, content: answer)
            assert self.instance.send_content(True) == success
            assert (self.get_state() == "refus\u00e9") == (success == False)

        # an error of the program is a refusal, the window continues
        self.instance.set_request_method(lambda key, content: 1 / 0)
        assert self.instance.send_content(True) == False
        assert [type(error) for error in self.receivedErrors] == [ZeroDivisionError]
        self.receivedErrors.clear()

        # a device which does not answer receives nothing
        self.show(value)
        self.instance.show_value(value, False)
        assert self.instance.send_content(True) == False
        assert self.requests == []

    def test_fields(self):
        value = create_number("fade", 300, 0, 60000, "ms")
        control = self.show(value)
        assert control.inputValue == "300"
        control.receive_text("45")
        # nothing is sent before the button, and the device never replaces what the user is writing
        value.confirm_value(200)
        self.instance.show_value(value)
        assert (control.inputValue, self.requests) == ("45", [])
        self.instance.get_own_element("send").receive_change(None)
        assert self.requests == [("fade", 45)]
        assert control.inputValue == "200"

        # the key Enter does the same thing
        control.receive_text("50")
        control.receive_return()
        assert self.requests == [("fade", 45), ("fade", 50)]

        # refused: the user can correct the text
        for text in ["70000", "abc", ""]:
            control.receive_text(text)
            assert self.instance.send_text() == False
            assert (control.inputValue, self.get_state()) == (text, "refus\u00e9")

        # numbers with decimals, and a number in a value without type
        control = self.show(create_number("temperature", 20.5))
        control.receive_text("21,5")
        assert self.instance.send_text() == True
        control = self.show(create_value(HomeAutomationDeviceValue, "level", 5))
        control.receive_text("6")
        assert self.instance.send_text() == True
        assert self.requests == [("level", 6)]

        # a secret disappears from the field when it is sent
        control = self.show(create_value(HomeAutomationDeviceTextValue, "code", "1234", isSecret=True))
        control.receive_text(SECRET_CODE)
        assert self.instance.send_text() == True
        assert (self.requests, control.inputValue) == ([("code", SECRET_CODE)], "")

    def test_rows_count(self):
        for value, rowsCount in [(create_value(HomeAutomationDeviceBooleanValue, "on"), 1), (create_number("power", isWritable=False), 1), (create_number("brightness", 5, 0, 100), 2), (create_number("free"), 2), (create_value(HomeAutomationDeviceColorValue, "color"), 7), (create_value(HomeAutomationDeviceChoiceValue, "mode", homeAutomationDeviceValueChoices=MODES), 2)]:
            self.show(value)
            assert self.instance.get_rows_count(300, DEVICE_EDITOR_ROW_HEIGHT) == rowsCount

        assert self.instance.get_rows_count(300, 0) == 1

    def test_small_line(self):
        # the elements stay in the line, also in a small one
        window = QtTool.create_window("test", 400, 300)

        for value in [create_value(HomeAutomationDeviceBooleanValue, "on"), create_number("brightness", 5, 0, 100), create_number("free", 5), create_number("power", 5, isWritable=False)]:
            self.show(value)
            widget = self.instance.create_widget(window)

            for width, height in [(300, 72), (40, 20), (1, 1)]:
                QtTool.place_widget(widget, (0, 0, width, height))
                self.instance.place_elements()

                for element in self.instance.get_elements().values():
                    place = element.get_widget().geometry()
                    assert place.isEmpty() or (place.x() >= 0 and place.y() >= 0 and place.right() <= width + 1)

            self.instance.remove_widget()

        QtTool.close_widget(window)

        # nothing is shown: nothing to place
        self.coreClass(readOnly=False).place_elements()

    def test_words(self):
        # all the words of the core have a text
        words = HOME_AUTOMATION_ROLES + BINARY_SENSOR_TYPES + MEASURE_SENSOR_TYPES + [choice["name"] for choice in BUTTON_GESTURES_CHOICES]
        words += [value.homeAutomationDeviceValueKey for device in [create_lamp(), create_sensor().multiDeviceParts[0], create_sensor().multiDeviceParts[1]] for value in device.get_attributes_values(create_rooms())]

        for word in words:
            assert HomeAutomationDeviceValueEditor.get_word(word) != word, word

        assert HomeAutomationDeviceValueEditor.get_word("word of a mod") == "word of a mod"
