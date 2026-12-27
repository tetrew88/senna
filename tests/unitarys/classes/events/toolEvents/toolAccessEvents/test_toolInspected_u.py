"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolAccessEvents.toolInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolInspected
    target = ToolTarget()
    mothers = (ToolAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "toolAccessEvent",
        "event": "tool inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool inspected event",
        "classDescription": "class contained all basic information/functinality of a tool inspected event"
    }
