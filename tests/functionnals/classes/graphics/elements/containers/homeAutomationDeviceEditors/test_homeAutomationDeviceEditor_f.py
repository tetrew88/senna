"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.homeAutomationDeviceEditors.homeAutomationDeviceEditor import *
from tests.commons.testHelpers.testDeviceEditors import *
from tests.commons.commonElementTests_f import *

class Test_homeAutomationDeviceEditor_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationDeviceEditor

            heritage:
                CommonElementTests_f

            test list (in addition to the inherited tests):
                a lamp is changed with its manager
                another thread gives the new values
                window
                text written during the answers
    """

    coreClass = HomeAutomationDeviceEditor
    values = {"editorIsComplete": True, "cardTitle": "Lamp"}

    def open_window(self, *devices):
        """
            method used for show the editor in a window, with a manager of devices
        """
        self.manager = create_manager(*devices)
        window = GraphicElement.get_element_class("GraphicWindow")(windowTitle="House", windowWidth=900, windowHeight=600, containerColumns=2, readOnly=False)
        self.instance.update({"elementColumns": 2})
        self.instance.set_request_method(self.manager.request_value)
        self.instance.set_update_method(self.manager.update_device)
        self.instance.set_place_method(window.place_elements)
        self.addCleanup(window.close)
        window.add_element(self.instance)
        window.open()

        return window

    def test_scenario_manager(self):
        lamp = create_lamp()
        rooms = create_rooms()
        window = self.open_window(lamp)
        self.instance.set_places(rooms)
        self.instance.show_device(lamp)
        line = self.instance.get_element(f"{lamp.uuid}:brightness")
        line.get_control().receive_change(40)
        assert [value.homeAutomationDeviceValueKey for value in lamp.get_waiting_values()] == ["brightness"]
        assert line.get_own_element("state").displayText == "40 % (demand\u00e9)"

        # the protocol gives the answer of the lamp
        self.manager.confirm_value(lamp.uuid, "brightness", 40)
        self.instance.show_device(lamp)
        assert line.get_own_element("state").displayText == "40 %"

        # name and place of the lamp
        line = self.instance.get_element(f"{lamp.uuid}:homeAutomationDeviceName")
        line.get_control().receive_text("Table")
        line.get_own_element("send").receive_change(None)
        assert (lamp.homeAutomationDeviceName, self.instance.cardTitle) == ("Table", "Table")
        self.instance.get_element(f"{lamp.uuid}:homeAutomationDevicePlaceId").get_control().receive_change(rooms[1].placeId)
        assert lamp.homeAutomationDevicePlaceId == rooms[1].placeId

        # the lamp does not answer anymore
        self.manager.set_device_unreachable(lamp.uuid)
        self.instance.show_device(lamp)
        assert self.instance.get_element("deviceState") is not None
        assert window.get_widget().isVisible() == True

    def test_scenario_other_thread(self):
        lamp = create_lamp()
        self.open_window(lamp)
        thread = threading.Thread(target=lambda: self.instance.show_device(lamp))
        thread.start()
        thread.join()
        assert self.wait_for(lambda: self.instance.get_device() is lamp) == True
        assert self.instance.get_element(f"{lamp.uuid}:on").get_widget() is not None

    def test_scenario_window(self):
        # the card takes the rows that it needs, and the window scrolls
        lamp = create_lamp()
        window = self.open_window(lamp)
        QtTool.refresh_application()
        firstHeight = self.instance.get_widget().height()
        self.instance.show_device(lamp)

        for width in [900, 400, 1200]:
            window.get_widget().resize(width, 600)
            QtTool.refresh_application()
            assert self.instance.get_widget().height() > firstHeight

            # all the lines are in the card
            for element in self.instance.get_elements().values():
                place = element.get_widget().geometry()
                assert place.bottom() <= self.instance.get_widget().height() and place.right() <= self.instance.get_widget().width()

    def test_scenario_text_during_answers(self):
        lamp = create_lamp()
        self.open_window(lamp)
        self.instance.show_device(lamp)
        field = self.instance.get_element(f"{lamp.uuid}:fade").get_control()
        field.receive_text("12")

        for brightness in range(5):
            self.manager.confirm_value(lamp.uuid, "brightness", brightness)
            self.instance.show_device(lamp)

        assert field.inputValue == "12"
