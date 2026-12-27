"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_processTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessTimeToLiveResetted
    target = ProcessTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ProcessTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "processLifeCycleEvent",
        "event": "process time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a process time to live resetted event"
    }
