"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostTimeToLiveUpdated
    target = SennaHostTarget()
    mothers = (HostTimeToLiveUpdated, SennaHostLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "sennaHostLifeCycleEvent",
        "event": "senna host time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host time to live updated event",
        "classDescription": "class contained all basic information/functinality of a senna host time to live updated event"
    }
