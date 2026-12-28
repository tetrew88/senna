"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessTimeToLiveUpdated
    target = SennaProcessTarget()
    mothers = (ProcessTimeToLiveUpdated, SennaProcessLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "sennaProcessLifeCycleEvent",
        "event": "senna process time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process time to live updated event",
        "classDescription": "class contained all basic information/functinality of a senna process time to live updated event"
    }
