"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostLost import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostLost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostLost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostLost
    target = SennaHostTarget()
    mothers = (HostLost, SennaHostStateEvent)
    defaultValues = {
        "stateName": "hostState",
        "oldState": "",
        "newState": "",
        "eventType": "sennaHostStateEvent",
        "event": "senna host lost",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host lost event",
        "classDescription": "class contained all basic information/functinality of a senna host lost event"
    }
