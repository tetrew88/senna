"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolUpdated
    target = ToolTarget()
    mothers = (ToolLifeCycleEvent,)
    defaultValues = {
        "eventType": "toolLifeCycleEvent",
        "event": "tool updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool updated event",
        "classDescription": "class contained all basic information/functinality of a tool updated event"
    }
