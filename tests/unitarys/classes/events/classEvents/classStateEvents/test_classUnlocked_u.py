"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStateEvents.classUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_classUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassUnlocked
    target = MainClassTarget()
    mothers = (ClassStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "classStateEvent",
        "event": "class unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class unlocked event",
        "classDescription": "class contained all basic information/functinality of a class unlocked event"
    }
