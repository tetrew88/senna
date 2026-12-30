"""extra import"""
import unittest

"""core imports"""
from globalValues import BUTTON_SWIPE_UP
from globalValues import MAX_REMOTE_CONTROLLER_BUTTONS
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.remoteController import *
from classes.homeAutomation.homeAutomationDevices.sensors.sensor import Sensor
from classes.homeAutomation.homeAutomationDevices.sensors.buttonControllers.buttonController import ButtonController
from tests.commons.commonDeviceTests_u import *

class Test_remoteController_u(CommonDeviceTests_u, unittest.TestCase):
    """
        testing class of the RemoteController

            heritage:
                CommonDeviceTests_u

            test list (in addition to the inherited tests):
                buttons count
    """

    coreClass = RemoteController
    mothers = (Sensor, ButtonController,)
    valuesKeys = ["button1"]

    def test_buttons_count(self):
        remote = RemoteController(buttonsCount=4, readOnly=False)
        assert (remote.buttonsCount, remote.get_buttons_keys()) == (4, ["button1", "button2", "button3", "button4"])
        with self.assertRaises(PermissionError):
            remote.buttonsCount = 2
        remote.confirm_value("button3", BUTTON_SWIPE_UP)
        assert (remote.get_last_gesture(3), remote.get_last_gesture(1)) == (BUTTON_SWIPE_UP, None)

        # the buttons come back with the saved values
        remote.remove_value("button4")
        rebuilt = RemoteController.__init_from_dict__(remote.to_dict())
        assert (rebuilt.buttonsCount, rebuilt.get_last_gesture(3)) == (3, BUTTON_SWIPE_UP)

        for buttonsCount in (0, -1, MAX_REMOTE_CONTROLLER_BUTTONS + 1, True, 1.5, "4", None):
            with self.assertRaises(TypeError):
                RemoteController(buttonsCount=buttonsCount)
