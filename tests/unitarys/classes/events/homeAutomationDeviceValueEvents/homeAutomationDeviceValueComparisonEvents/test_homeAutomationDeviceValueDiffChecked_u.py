"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueComparisonEvents.homeAutomationDeviceValueDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationDeviceValueDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueDiffChecked

            heritage:
                CommonDiffTests_u

            test list (in addition to the inherited tests):
                secret contents are hidden
    """

    eventClass = HomeAutomationDeviceValueDiffChecked
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationDeviceValueComparisonEvent",
        "event": "home automation device value diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value diff checked event",
        "classDescription": "class contained all basic information/functinality of a home automation device value diff checked event"
    }

    def test_secret_contents_are_hidden(self):
        # one of the two values is secret: it is enough for hide the contents
        for isSecret in ((True, False), (False, True)):
            values = [HomeAutomationDeviceValue(homeAutomationDeviceValueConfirmed=content, homeAutomationDeviceValueIsSecret=secret) for content, secret in zip(("4821", "7359"), isSecret)]
            assert self.instance.compare_instances(*values) == True
            assert self.instance.differences["homeAutomationDeviceValueConfirmed"] == {"old": "hidden", "new": "hidden"}
            assert "homeAutomationDeviceValueRequested" not in self.instance.differences

        # the content of a value which is not secret is written
        assert self.instance.compare_instances(HomeAutomationDeviceValue(homeAutomationDeviceValueConfirmed=20), HomeAutomationDeviceValue(homeAutomationDeviceValueConfirmed=50)) == True
        assert self.instance.differences["homeAutomationDeviceValueConfirmed"] == {"old": 20, "new": 50}
