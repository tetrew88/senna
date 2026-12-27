"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostUnreachable import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostUnreachable_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostUnreachable

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostUnreachable
    target = SennaHostTarget()
    mothers = (HostUnreachable, SennaHostStateEvent)
    defaultValues = {
        "stateName": "hostState",
        "oldState": "",
        "newState": "",
        "eventType": "sennaHostStateEvent",
        "event": "senna host unreachable",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of senna host unreachable event",
        "classDescription": "class contained all basic information/functinality of a senna host unreachable event"
    }
