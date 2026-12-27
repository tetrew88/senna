"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostStateEvents.sennaHostUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostUnlocked
    target = SennaHostTarget()
    mothers = (HostUnlocked, SennaHostStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaHostStateEvent",
        "event": "senna host unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host unlocked event",
        "classDescription": "class contained all basic information/functinality of a senna host unlocked event"
    }
