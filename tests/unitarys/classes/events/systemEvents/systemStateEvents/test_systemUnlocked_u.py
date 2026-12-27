"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemUnlocked
    target = SystemTarget()
    mothers = (SystemStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStateEvent",
        "event": "system unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system unlocked event",
        "classDescription": "class contained all basic information/functinality of a system unlocked event"
    }
