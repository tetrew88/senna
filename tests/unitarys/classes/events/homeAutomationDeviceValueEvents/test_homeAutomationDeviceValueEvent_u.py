"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueEvent

            heritage:
                CommonTargetEventTests_u

            test list (in addition to the inherited tests):
                set_device
                secret value
    """

    eventClass = HomeAutomationDeviceValueEvent
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "homeAutomationDeviceValueEvent",
        "event": "home automation device value event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value event",
        "classDescription": "class contained all basic information/functinality of all home automation device value event of the core"
    }

    def test_set_device(self):
        device = HomeAutomationDevice(homeAutomationDeviceName="ceiling", homeAutomationDeviceAddress="198.51.100.7")
        assert self.instance.set_device(device) == True
        assert (self.instance.targetHomeAutomationDeviceUuid, self.instance.targetHomeAutomationDeviceName) == (device.uuid, "ceiling")
        assert "198.51.100.7" not in self.instance.to_json()

        device._homeAutomationDeviceName = 1
        for refusedDevice in (device, HomeAutomationDeviceValue(), "ceiling", None):
            assert self.instance.set_device(refusedDevice) == False
        self.instance.lock()
        assert self.instance.set_device(HomeAutomationDevice()) == False
        assert self.instance.targetHomeAutomationDeviceName == "ceiling"

    def test_secret_value(self):
        value = HomeAutomationDeviceValue(homeAutomationDeviceValueKey="code", homeAutomationDeviceValueConfirmed="valeur-secrete", homeAutomationDeviceValueIsSecret=True)
        assert self.instance.set_target_from_instance(value) == True
        assert self.instance.targetHomeAutomationDeviceValueIsSecret == True
        assert (self.instance.targetHomeAutomationDeviceValueConfirmed, self.instance.targetHomeAutomationDeviceValueRequested) == (None, None)
