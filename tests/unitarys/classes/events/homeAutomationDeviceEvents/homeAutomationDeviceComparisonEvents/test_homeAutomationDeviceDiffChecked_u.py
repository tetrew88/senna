"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceComparisonEvents.homeAutomationDeviceDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceDiffChecked

            heritage:
                CommonDiffTests_u

            test list (in addition to the inherited tests):
                address and secret values are hidden
    """

    eventClass = HomeAutomationDeviceDiffChecked
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceComparisonEvent",
        "event": "home automation device diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device diff checked event",
        "classDescription": "class contained all basic information/functinality of a home automation device diff checked event"
    }

    def test_address_and_secret_values_are_hidden(self):
        devices = []

        for address, code, brightness in (("198.51.100.7", "4821", 20), ("198.51.100.8", "7359", 50)):
            devices.append(HomeAutomationDevice(homeAutomationDeviceAddress=address, homeAutomationDeviceValues=[
                HomeAutomationDeviceValue(homeAutomationDeviceValueKey="code", homeAutomationDeviceValueConfirmed=code, homeAutomationDeviceValueIsSecret=True),
                HomeAutomationDeviceValue(homeAutomationDeviceValueKey="brightness", homeAutomationDeviceValueConfirmed=brightness)
            ]))

        assert self.instance.compare_instances(*devices) == True
        assert self.instance.differences["homeAutomationDeviceAddress"] == {"old": "hidden", "new": "hidden"}
        assert self.instance.differences["homeAutomationDeviceValues"]["new"] == {"code": {"confirmed": "hidden", "requested": "hidden"}, "brightness": {"confirmed": 50, "requested": None}}

        for secret in ("198.51.100", "4821", "7359"):
            assert secret not in str(self.instance)
            assert secret not in str(self.instance.differences)
