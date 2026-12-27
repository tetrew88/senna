"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemTimeToLiveResetted
    target = SystemTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (SystemTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "systemLifeCycleEvent",
        "event": "system time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a system time to live resetted event"
    }
