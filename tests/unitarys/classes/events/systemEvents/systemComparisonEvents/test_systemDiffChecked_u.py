"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComparisonEvents.systemDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_systemDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the SystemDiffChecked

            heritage:
                CommonDiffTests_u

            test list (in addition to the inherited tests):
                compare instances hides the addresses
    """

    eventClass = SystemDiffChecked
    target = SystemTarget()
    mothers = (SystemComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemComparisonEvent",
        "event": "system diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system diff checked event",
        "classDescription": "class contained all basic information/functinality of a system diff checked event"
    }

    def test_compare_instances_hides_the_addresses(self):
        source = self.target.build_source()
        other = self.target.build_source()
        other.systemIp = "198.51.100.7"
        other.systemMacAddress = "02:00:00:aa:bb:01"
        assert self.instance.compare_instances(source, other) == True
        assert self.instance.differences["systemIp"] == {"old": BASIC_HIDDEN_VALUE, "new": BASIC_HIDDEN_VALUE}
        assert self.instance.differences["systemMacAddress"] == {"old": BASIC_HIDDEN_VALUE, "new": BASIC_HIDDEN_VALUE}
        assert "198.51.100.7" not in self.instance.to_json()
