"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostLifeCycleEvent
    target = SennaHostTarget()
    mothers = (HostLifeCycleEvent, SennaHostEvent)
    defaultValues = {
        "eventType": "sennaHostLifeCycleEvent",
        "event": "senna host life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host life cycle event",
        "classDescription": "class contained all basic information/functinality of a senna host life cycle event"
    }
