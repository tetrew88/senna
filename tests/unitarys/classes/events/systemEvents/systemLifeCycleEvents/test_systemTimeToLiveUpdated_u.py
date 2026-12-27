"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemTimeToLiveUpdated
    target = SystemTarget()
    mothers = (SystemLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "systemLifeCycleEvent",
        "event": "system time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system time to live updated event",
        "classDescription": "class contained all basic information/functinality of a system time to live updated event"
    }
