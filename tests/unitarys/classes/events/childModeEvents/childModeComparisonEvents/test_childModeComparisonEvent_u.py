"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeComparisonEvents.childModeComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_childModeComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ChildModeComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ChildModeComparisonEvent
    target = ChildModeTarget()
    mothers = (ClassComparisonEvent, ChildModeEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "childModeComparisonEvent",
        "event": "child mode comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode comparison event",
        "classDescription": "class contained all basic information/functinality of a child mode comparison event"
    }
