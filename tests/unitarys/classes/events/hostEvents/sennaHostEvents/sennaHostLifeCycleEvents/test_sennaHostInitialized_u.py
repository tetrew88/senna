"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostInitialized
    target = SennaHostTarget()
    mothers = (HostInitialized, SennaHostLifeCycleEvent)
    defaultValues = {
        "eventType": "sennaHostLifeCycleEvent",
        "event": "senna host initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host initialized event",
        "classDescription": "class contained all basic information/functinality of a senna host initialized event"
    }
