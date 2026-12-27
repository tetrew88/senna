"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostExpired
    target = SennaHostTarget()
    mothers = (HostExpired, SennaHostLifeCycleEvent)
    defaultValues = {
        "eventType": "sennaHostLifeCycleEvent",
        "event": "senna host expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host expired event",
        "classDescription": "class contained all basic information/functinality of a senna host expired event"
    }
