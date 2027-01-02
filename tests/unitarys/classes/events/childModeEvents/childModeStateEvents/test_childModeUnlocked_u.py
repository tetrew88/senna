"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeStateEvents.childModeUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeUnlocked
    target = ChildModeTarget()
    mothers = (ChildModeStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "childModeStateEvent",
        "event": "child mode unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode unlocked event",
        "classDescription": "class contained all basic information/functinality of a child mode unlocked event"
    }
