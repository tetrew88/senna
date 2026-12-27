"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolLifeCycleEvent
    target = ToolTarget()
    mothers = (ClassLifeCycleEvent, ToolEvent)
    defaultValues = {
        "eventType": "toolLifeCycleEvent",
        "event": "tool life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool life cycle event",
        "classDescription": "class contained all basic information/functinality of a tool life cycle event"
    }
