"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessTimeToLiveResetted
    target = SennaProcessTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ProcessTimeToLiveResetted, SennaProcessTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "sennaProcessLifeCycleEvent",
        "event": "senna process time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a senna process time to live resetted event"
    }
