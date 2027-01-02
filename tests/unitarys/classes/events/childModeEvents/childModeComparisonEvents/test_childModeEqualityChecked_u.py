"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeComparisonEvents.childModeEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_childModeEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ChildModeEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ChildModeEqualityChecked
    target = ChildModeTarget()
    mothers = (ChildModeComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "childModeComparisonEvent",
        "event": "child mode equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode equality checked event",
        "classDescription": "class contained all basic information/functinality of a child mode equality checked event"
    }
