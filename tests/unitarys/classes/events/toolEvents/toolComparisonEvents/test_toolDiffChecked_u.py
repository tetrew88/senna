"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolComparisonEvents.toolDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_toolDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ToolDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ToolDiffChecked
    target = ToolTarget()
    mothers = (ToolComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "toolComparisonEvent",
        "event": "tool diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool diff checked event",
        "classDescription": "class contained all basic information/functinality of a tool diff checked event"
    }
