"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueOperationEvents.homeAutomationDeviceValueOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueOperationEvent

            heritage:
                CommonTargetEventTests_u

            test list (in addition to the inherited tests):
                set_change
                set_change of a secret value
    """

    eventClass = HomeAutomationDeviceValueOperationEvent
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueEvent,)
    defaultValues = {
        "homeAutomationDeviceValueAction": "",
        "oldValue": None,
        "newValue": None,
        "eventType": "homeAutomationDeviceValueOperationEvent",
        "event": "home automation device value operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value operation event",
        "classDescription": "class contained all basic information/functinality of all home automation device value operation event of the core"
    }

    def test_set_change(self):
        source = self.target.build_source()

        for oldValue, newValue in ((20, 50.5), (None, True), ("red", None)):
            assert self.instance.set_change(source, oldValue, newValue) == True
            assert (self.instance.oldValue, self.instance.newValue) == (oldValue, newValue)
            assert self.instance.targetClassUuid == source.uuid

        for arguments in ((source, [1], 1), (source, 1, {"a": 1}), ("bad", 1, 2)):
            assert self.instance.set_change(*arguments) == False
        self.instance.lock()
        assert self.instance.set_change(source, 1, 2) == False
        assert (self.instance.oldValue, self.instance.newValue) == ("red", None)

    def test_set_change_of_a_secret_value(self):
        value = HomeAutomationDeviceValue(homeAutomationDeviceValueKey="code", homeAutomationDeviceValueIsSecret=True)
        assert self.instance.set_change(value, "valeur-secrete", "jeton-secret") == True
        assert (self.instance.oldValue, self.instance.newValue) == (None, None)

        for exported in (self.instance.to_json(), str(self.instance)):
            assert "secret" not in exported.replace("IsSecret", "").replace("valueIsSecret", "")
