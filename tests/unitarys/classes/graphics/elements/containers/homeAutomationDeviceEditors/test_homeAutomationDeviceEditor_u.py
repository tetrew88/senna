"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.homeAutomation.homeAutomationDevices.controllableDevices.coverControllers.coverController import CoverController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.lockControllers.lockController import LockController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.sirenControllers.sirenController import SirenController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.switches.plug import Plug
from classes.homeAutomation.homeAutomationDevices.controllableDevices.thermostatControllers.thermostatController import ThermostatController
from classes.homeAutomation.homeAutomationDevices.controllableDevices.valveControllers.valveController import ValveController
from classes.graphics.elements.containers.homeAutomationDeviceEditors.homeAutomationDeviceEditor import *
from tests.commons.testHelpers.testDeviceEditors import *
from tests.commons.commonElementTests_u import *

class Test_homeAutomationDeviceEditor_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceEditor

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                program methods
                show device
                shown values
                device which does not answer
                parts
                pages
                nothing to change
                refused orders
                devices of the core
                rights of the user
    """

    coreClass = HomeAutomationDeviceEditor
    values = {"editorIsComplete": True, "cardTitle": "Lamp"}
    badValues = {"editorIsComplete": [1, None, "True"]}

    def get_keys(self):
        """
            method used for get the keys of the lines, in their order
        """
        return [element.get_device_value().homeAutomationDeviceValueKey for element in self.instance.get_elements().values() if isinstance(element, GraphicElement.get_element_class("HomeAutomationDeviceValueEditor"))]

    def test_program_methods(self):
        for method in [self.instance.set_request_method, self.instance.set_update_method, self.instance.set_place_method]:
            assert [method(value) for value in [print, None, "print"]] == [True, True, False]

        assert [self.instance.set_places(value) for value in [[], None, "Kitchen"]] == [True, True, False]

    def test_show_device(self):
        assert [self.instance.show_device(value) for value in [5, "lamp"]] == [False, False]
        assert self.coreClass().show_device(create_lamp()) == False
        lamp = create_lamp()
        assert self.instance.show_device(lamp) == True
        assert (self.instance.get_device(), self.instance.cardTitle) == (lamp, "Ceiling")

        # the same lines stay, only their content changes
        elements = self.instance.get_elements()
        lamp.confirm_value("brightness", 30)
        self.instance.show_device(lamp)
        assert self.instance.get_elements() == elements
        assert elements[f"{lamp.uuid}:brightness"].get_control().sliderValue == 30

        # new limits: the line changes, the others stay
        placesCount = []
        self.instance.set_place_method(lambda: placesCount.append(1))
        lamp.get_value("brightness").set_limits(0, 50)
        self.instance.show_device(lamp)
        assert (elements[f"{lamp.uuid}:brightness"].get_control().sliderMaximum, placesCount) == (50, [1])

        assert self.instance.show_device(None) == True
        assert (self.instance.get_device(), self.instance.get_elements(), self.instance.cardTitle) == (None, {}, DEVICE_EDITOR_TEXTS["noDevice"])

    def test_shown_values(self):
        placesCount = []
        lamp = create_lamp()
        self.instance.set_place_method(lambda: placesCount.append(1))
        self.instance.editorIsComplete = False
        self.instance.show_device(lamp)
        assert self.get_keys() == ["on", "brightness", "color", "mode", "code", "power"]
        assert placesCount == [1]

        # the button shows the advanced values, and the attributes if the program can change them
        self.instance.get_element("allValues").receive_change(True)
        assert self.get_keys() == ["on", "brightness", "color", "mode", "code", "power", "fade", "version"]
        assert placesCount == [1, 1]
        self.instance.set_update_method(lambda deviceUuid, updateData: True)
        self.instance.refresh()
        attributes = ["homeAutomationDeviceName", "homeAutomationDeviceRole", "homeAutomationDeviceManufacturer", "homeAutomationDeviceModel", "isActive", "lightBulbSocket"]
        assert self.get_keys() == ["on", "brightness", "color", "mode", "code", "power"] + attributes + ["fade", "version"]
        self.instance.set_places(create_rooms())
        self.instance.refresh()
        assert self.get_keys()[7] == "homeAutomationDevicePlaceId"

    def test_device_which_does_not_answer(self):
        lamp = create_lamp()
        self.instance.set_update_method(print)
        self.instance.show_device(lamp)
        assert self.instance.get_element("deviceState").displayText == DEVICE_EDITOR_TEXTS["unreachable"]
        assert self.instance.get_element(f"{lamp.uuid}:on").get_control().elementIsEnabled == False
        # its name is in senna: it can always be changed
        assert self.instance.get_element(f"{lamp.uuid}:homeAutomationDeviceName").get_control().elementIsEnabled == True

        lamp.set_reachable()
        self.instance.show_device(lamp)
        assert self.instance.get_element("deviceState") is None
        assert self.instance.get_element(f"{lamp.uuid}:on").get_control().elementIsEnabled == True

        lamp.isActive = False
        self.instance.show_device(lamp)
        assert self.instance.get_element("deviceState").displayText == DEVICE_EDITOR_TEXTS["disabled"]

        # a locked device never changes
        lamp.readOnly = True
        self.instance.show_device(lamp)
        assert self.instance.get_element(f"{lamp.uuid}:homeAutomationDeviceName").get_control().elementIsEnabled == False

    def test_parts(self):
        sensor = create_sensor()
        self.instance.show_device(sensor)
        names = [name.replace(sensor.multiDeviceParts[0].uuid, "0").replace(sensor.multiDeviceParts[1].uuid, "1") for name in self.instance.get_elements()]
        assert names == ["deviceState", "part:0", "0:detected", "part:1", "1:measure"]

        # two columns: a value is never placed above the name of its part
        cells = self.instance.get_cells(2, 300)
        assert cells[f"{sensor.multiDeviceParts[1].uuid}:measure"][:2] == (0, 4)

    def test_pages(self):
        lamp = create_lamp()

        for number in range(2 * DEVICE_EDITOR_MAX_VALUES):
            assert lamp.add_value(create_number(f"setting{number}", number, 0, 100, isAdvanced=True)) == True

        self.instance.show_device(lamp)
        assert (len(self.get_keys()), self.instance.get_element("page").displayText) == (DEVICE_EDITOR_MAX_VALUES, "Page 1 / 3")
        assert (self.instance.get_element("previous").elementIsEnabled, self.instance.get_element("next").elementIsEnabled) == (False, True)
        self.instance.get_element("next").receive_change(None)
        self.instance.get_element("next").receive_change(None)
        assert (len(self.get_keys()), self.instance.get_element("page").displayText) == (8, "Page 3 / 3")
        assert (self.instance.get_element("previous").elementIsEnabled, self.instance.get_element("next").elementIsEnabled) == (True, False)

        # the page disappears with its values, another device begins at the first page
        for number in range(10, 2 * DEVICE_EDITOR_MAX_VALUES):
            lamp.remove_value(f"setting{number}")

        self.instance.show_device(lamp)
        assert self.instance.get_element("page") is None
        self.instance.change_page(-5)
        assert self.instance._pageNumber == 0

    def test_nothing_to_change(self):
        lamp = HomeAutomationDevice(homeAutomationDeviceName="empty", readOnly=False)
        self.instance.show_device(lamp)
        assert list(self.instance.get_elements()) == ["deviceState", "noValue"]

    def test_refused_orders(self):
        # without method, or with a method which refuses
        assert self.instance.request_value("uuid", "on", True) == False
        assert self.instance.change_attribute("uuid", "isActive", True) == False
        self.instance.set_request_method(lambda *values: False)
        self.instance.set_update_method(lambda *values: False)
        assert self.instance.request_value("uuid", "on", True) == False
        assert self.instance.change_attribute("uuid", "isActive", True) == False

    def test_devices_of_the_core(self):
        self.instance.set_update_method(lambda deviceUuid, updateData: True)
        controls = {
            Plug: {"on": "SwitchButton", "power": None, "energy": None},
            CoverController: {"position": "Slider", "movement": "ChoiceInput", "coverType": "ChoiceInput"},
            LockController: {"doorLocked": "SwitchButton", "jammed": None},
            ThermostatController: {"wantedTemperature": "Slider", "thermostatMode": "ChoiceInput", "temperature": None, "heating": None},
            ValveController: {"valveOpen": "SwitchButton", "valveType": "ChoiceInput"},
            SirenController: {"on": "SwitchButton", "volume": "Slider", "sirenMaximumDuration": "NumberInput"}
        }

        for deviceClass, deviceControls in controls.items():
            device = deviceClass(homeAutomationDeviceName="device", readOnly=False)
            assert self.instance.show_device(device) == True

            for key, controlName in deviceControls.items():
                line = self.instance.get_element(f"{device.uuid}:{key}")
                control = line.get_control()
                assert (control is None) == (controlName is None), key
                assert control is None or isinstance(control, GraphicElement.get_element_class(controlName)), key

            # each value and each choice has its text for the user
            for value in device.homeAutomationDeviceValues + device.get_attributes_values():
                assert value.homeAutomationDeviceValueKey in DEVICE_EDITOR_WORDS, value.homeAutomationDeviceValueKey
                for choice in value.homeAutomationDeviceValueChoices:
                    assert choice["name"] in DEVICE_EDITOR_WORDS, choice["name"]

    def test_rights_of_the_user(self):
        assert [self.instance.set_right_method(value) for value in ["bad", print, None]] == [False, True, True]
        lamp = create_lamp()
        lamp.set_reachable()
        request, update = mock.Mock(return_value=True), mock.Mock(return_value=True)
        rights = []
        self.instance.set_request_method(request)
        self.instance.set_update_method(update)
        self.instance.set_right_method(lambda name: name in rights)
        self.instance.show_device(lamp)

        for right, key, isAttribute in [("controlLights", "on", False), ("manageDevices", "homeAutomationDeviceName", True)]:
            assert self.instance.can_be_changed(lamp, isAttribute) == False
            rights.append(right)
            assert self.instance.can_be_changed(lamp, isAttribute) == True
        assert self.instance.request_value(lamp.uuid, "on", True) == self.instance.change_attribute(lamp.uuid, "homeAutomationDeviceName", "a") == True

        # checked again when the user touches the line
        rights.clear()
        assert self.instance.request_value(lamp.uuid, "on", True) == self.instance.change_attribute(lamp.uuid, "homeAutomationDeviceName", "b") == False
        assert (request.call_count, update.call_count) == (1, 1)
