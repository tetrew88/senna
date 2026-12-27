"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolDeleted
    target = ToolTarget()
    mothers = (ToolLifeCycleEvent,)
    defaultValues = {
        "eventType": "toolLifeCycleEvent",
        "event": "tool deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool deleted event",
        "classDescription": "class contained all basic information/functinality of a tool deleted event"
    }
