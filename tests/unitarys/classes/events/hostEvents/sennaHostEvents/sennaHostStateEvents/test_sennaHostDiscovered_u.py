"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostDiscovered import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostDiscovered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostDiscovered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostDiscovered
    target = SennaHostTarget()
    mothers = (HostDiscovered, SennaHostStateEvent)
    defaultValues = {
        "stateName": "hostState",
        "oldState": "",
        "newState": "",
        "eventType": "sennaHostStateEvent",
        "event": "senna host discovered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host discovered event",
        "classDescription": "class contained all basic information/functinality of a senna host discovered event"
    }
