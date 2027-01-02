"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeComparisonEvents.childModeDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_childModeDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ChildModeDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ChildModeDiffChecked
    target = ChildModeTarget()
    mothers = (ChildModeComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "childModeComparisonEvent",
        "event": "child mode diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode diff checked event",
        "classDescription": "class contained all basic information/functinality of a child mode diff checked event"
    }
