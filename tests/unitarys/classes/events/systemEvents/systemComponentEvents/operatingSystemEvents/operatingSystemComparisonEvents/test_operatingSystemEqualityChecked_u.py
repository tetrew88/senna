"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemComparisonEvents.operatingSystemEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_operatingSystemEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = OperatingSystemEqualityChecked
    target = OperatingSystemTarget()
    mothers = (SystemComponentEqualityChecked, OperatingSystemComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "operatingSystemComparisonEvent",
        "event": "operating system equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system equality checked event",
        "classDescription": "class contained all basic information/functinality of an operating system equality checked event"
    }
