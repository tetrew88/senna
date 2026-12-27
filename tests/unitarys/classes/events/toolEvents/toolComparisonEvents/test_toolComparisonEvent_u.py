"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolComparisonEvents.toolComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_toolComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ToolComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ToolComparisonEvent
    target = ToolTarget()
    mothers = (ClassComparisonEvent, ToolEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "toolComparisonEvent",
        "event": "tool comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool comparison event",
        "classDescription": "class contained all basic information/functinality of a tool comparison event"
    }
