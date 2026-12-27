"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostTimeToLiveResetted
    target = SennaHostTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (HostTimeToLiveResetted, SennaHostTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "sennaHostLifeCycleEvent",
        "event": "senna host time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a senna host time to live resetted event"
    }
