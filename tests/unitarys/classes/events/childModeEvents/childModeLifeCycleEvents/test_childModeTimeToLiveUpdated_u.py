"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeTimeToLiveUpdated
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "childModeLifeCycleEvent",
        "event": "child mode time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode time to live updated event",
        "classDescription": "class contained all basic information/functinality of a child mode time to live updated event"
    }
