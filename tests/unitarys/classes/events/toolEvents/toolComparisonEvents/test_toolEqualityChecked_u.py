"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolComparisonEvents.toolEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_toolEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ToolEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ToolEqualityChecked
    target = ToolTarget()
    mothers = (ToolComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "toolComparisonEvent",
        "event": "tool equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool equality checked event",
        "classDescription": "class contained all basic information/functinality of a tool equality checked event"
    }
