"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolTimeToLiveUpdated
    target = ToolTarget()
    mothers = (ToolLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "toolLifeCycleEvent",
        "event": "tool time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool time to live updated event",
        "classDescription": "class contained all basic information/functinality of a tool time to live updated event"
    }
