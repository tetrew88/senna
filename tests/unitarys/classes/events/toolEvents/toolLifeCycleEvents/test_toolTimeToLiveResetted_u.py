"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolLifeCycleEvents.toolTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolTimeToLiveResetted
    target = ToolTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ToolTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "toolLifeCycleEvent",
        "event": "tool time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a tool time to live resetted event"
    }
