"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostEvent
    target = SennaHostTarget()
    mothers = (HostEvent,)
    defaultValues = {
        "eventType": "sennaHostEvent",
        "event": "senna host event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host event",
        "classDescription": "class contained all basic information/functinality of all senna host event of the core"
    }
