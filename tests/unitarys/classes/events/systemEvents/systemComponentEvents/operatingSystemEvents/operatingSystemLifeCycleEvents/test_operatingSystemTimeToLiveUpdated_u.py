"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemLifeCycleEvents.operatingSystemTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemTimeToLiveUpdated
    target = OperatingSystemTarget()
    mothers = (SystemComponentTimeToLiveUpdated, OperatingSystemLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "operatingSystemLifeCycleEvent",
        "event": "operating system time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system time to live updated event",
        "classDescription": "class contained all basic information/functinality of an operating system time to live updated event"
    }
