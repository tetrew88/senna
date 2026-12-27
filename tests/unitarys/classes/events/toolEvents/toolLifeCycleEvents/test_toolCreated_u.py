"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolCreated
    target = ToolTarget()
    mothers = (ToolLifeCycleEvent,)
    defaultValues = {
        "eventType": "toolLifeCycleEvent",
        "event": "tool created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool created event",
        "classDescription": "class contained all basic information/functinality of a tool created event"
    }
