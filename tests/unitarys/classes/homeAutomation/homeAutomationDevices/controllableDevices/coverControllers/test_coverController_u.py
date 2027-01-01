"""extra import"""
import unittest

"""core imports"""
from globalValues import HOME_AUTOMATION_ROLE_SHUTTER
from classes.homeAutomation.homeAutomationDevices.controllableDevices.coverControllers.coverController import *
from classes.homeAutomation.homeAutomationDevices.controllableDevices.controllableDevice import ControllableDevice
from tests.commons.commonDeviceTests_u import *

class Test_coverController_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the CoverController

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                position
                without position
                stop
                usual role
                state events
    """

    coreClass = CoverController
    mothers = (ControllableDevice,)
    valuesKeys = ["position", "movement"]
    role = HOME_AUTOMATION_ROLE_SHUTTER
    attributes = {"coverType": ("blind", [1, None, "a\nb"])}

    def test_position(self):
        cover = self.coreClass(readOnly=False)
        assert (cover.has_position(), cover.get_position(), cover.is_open(), cover.is_closed(), cover.is_moving()) == (True, None, False, False, False)

        for order, position in [(cover.open_cover, 100), (cover.close_cover, 0), (lambda: cover.set_position(50), 50)]:
            assert order() == True
            assert cover.get_value("position").homeAutomationDeviceValueRequested == position
            cover.confirm_value("position", position)
            assert (cover.get_position(), cover.is_open(), cover.is_closed()) == (position, position > 0, position == 0)

        for position in (-1, 101, "50", True, None):
            assert cover.set_position(position) == False, position

        for movement, isMoving in [("opening", True), ("closing", True), ("stopped", False)]:
            cover.confirm_value("movement", movement)
            assert cover.is_moving() == isMoving

    def test_without_position(self):
        cover = self.coreClass(readOnly=False)
        cover.remove_value("position")
        assert (cover.has_position(), cover.get_position(), cover.is_open(), cover.is_closed(), cover.set_position(50)) == (False, None, False, False, False)

        for order, movement in [(cover.open_cover, "opening"), (cover.close_cover, "closing"), (cover.stop_cover, "stopped")]:
            assert order() == True
            assert cover.get_value("movement").homeAutomationDeviceValueRequested == movement

        cover.remove_value("movement")
        assert cover.open_cover() == cover.close_cover() == cover.stop_cover() == cover.is_moving() == False

    def test_stop(self):
        cover = self.coreClass(readOnly=False)
        # the old position is forgotten: the protocol must not send it after the stop
        assert cover.open_cover() == cover.stop_cover() == True
        assert [value.homeAutomationDeviceValueKey for value in cover.get_waiting_values()] == ["movement"]
        assert cover.open_cover() == True
        assert [value.homeAutomationDeviceValueKey for value in cover.get_waiting_values()] == ["position"]
        # a refused order changes nothing
        assert cover.request_value("movement", "jump") == False
        assert [value.homeAutomationDeviceValueKey for value in cover.get_waiting_values()] == ["position"]

        # other value of the cover: the position is still asked
        cover.add_value(HomeAutomationDeviceBooleanValue(homeAutomationDeviceValueKey="light", homeAutomationDeviceValueIsWritable=True, readOnly=False))
        assert cover.request_value("light", True) == True
        assert len(cover.get_waiting_values()) == 2

    def test_usual_role(self):
        for coverType, role in [("", "shutter"), ("curtain", "shutter"), ("other", "shutter"), ("garageDoor", "gateOpening"), ("gate", "gateOpening"), (None, "shutter"), ([], "shutter")]:
            assert self.coreClass.get_usual_role(coverType) == role

        assert self.coreClass(coverType="garageDoor").homeAutomationDeviceRole == "gateOpening"
        assert self.coreClass(coverType="garageDoor", homeAutomationDeviceRole="").homeAutomationDeviceRole == ""

        # the role follows the type, until the user chooses it
        cover = self.coreClass(readOnly=False)
        cover.coverType = "gate"
        assert cover.homeAutomationDeviceRole == "gateOpening"
        cover.coverType = "blind"
        assert cover.homeAutomationDeviceRole == "shutter"
        cover.homeAutomationDeviceRole = "myRole"
        cover.coverType = "garageDoor"
        assert cover.homeAutomationDeviceRole == "myRole"
        assert cover.update({"homeAutomationDeviceRole": "shutter", "coverType": "gate"}) == True
        assert cover.homeAutomationDeviceRole == "shutter"

    def test_state_events(self):
        for key, oldContent, newContent, events in [("position", None, 30, ["deviceOpened"]), ("position", 0, 30, ["deviceOpened"]), ("position", 30, 60, []), ("position", 60, 0, ["deviceClosed"]), ("position", None, 0, []), ("position", 0, 0, []), ("movement", "stopped", "opening", [])]:
            assert self.instance.get_state_events(key, oldContent, newContent) == events
