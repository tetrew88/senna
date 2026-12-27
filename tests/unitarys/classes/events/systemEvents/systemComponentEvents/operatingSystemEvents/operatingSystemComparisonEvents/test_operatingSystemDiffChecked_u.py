"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_operatingSystemDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = OperatingSystemDiffChecked
    target = OperatingSystemTarget()
    mothers = (SystemComponentDiffChecked, OperatingSystemComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "operatingSystemComparisonEvent",
        "event": "operating system diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system diff checked event",
        "classDescription": "class contained all basic information/functinality of an operating system diff checked event"
    }
