"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemTimeToLiveResetted
    target = OperatingSystemTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (SystemComponentTimeToLiveResetted, OperatingSystemTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "operatingSystemLifeCycleEvent",
        "event": "operating system time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an operating system time to live resetted event"
    }
