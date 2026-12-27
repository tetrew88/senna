"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolAccessEvents.toolAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolAccessEvent
    target = ToolTarget()
    mothers = (ClassAccessEvent, ToolEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "toolAccessEvent",
        "event": "tool access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool access event",
        "classDescription": "class contained all basic information/functinality of a tool access event"
    }
