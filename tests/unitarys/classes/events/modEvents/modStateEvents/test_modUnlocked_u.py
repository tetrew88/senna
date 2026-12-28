"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStateEvents.modUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_modUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModUnlocked
    target = ModTarget()
    mothers = (ModStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "modStateEvent",
        "event": "mod unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod unlocked event",
        "classDescription": "class contained all basic information/functinality of a mod unlocked event"
    }
