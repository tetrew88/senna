"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolInitialized
    target = ToolTarget()
    mothers = (ToolLifeCycleEvent,)
    defaultValues = {
        "eventType": "toolLifeCycleEvent",
        "event": "tool initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool initialized event",
        "classDescription": "class contained all basic information/functinality of a tool initialized event"
    }
