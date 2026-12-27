"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostReachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostReachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostReachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostReachable
    target = SennaHostTarget()
    mothers = (HostReachable, SennaHostStateEvent)
    defaultValues = {
        "stateName": "hostState",
        "oldState": "",
        "newState": "",
        "eventType": "sennaHostStateEvent",
        "event": "senna host reachable",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host reachable event",
        "classDescription": "class contained all basic information/functinality of a senna host reachable event"
    }
