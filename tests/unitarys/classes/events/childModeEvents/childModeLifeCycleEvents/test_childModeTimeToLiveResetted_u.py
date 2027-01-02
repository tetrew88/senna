"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeTimeToLiveResetted
    target = ChildModeTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ChildModeTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "childModeLifeCycleEvent",
        "event": "child mode time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a child mode time to live resetted event"
    }
