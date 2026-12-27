"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processLifeCycleEvents.processTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessTimeToLiveUpdated
    target = ProcessTarget()
    mothers = (ProcessLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "processLifeCycleEvent",
        "event": "process time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process time to live updated event",
        "classDescription": "class contained all basic information/functinality of a process time to live updated event"
    }
