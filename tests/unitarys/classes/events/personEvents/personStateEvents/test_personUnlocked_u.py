"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_personUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonUnlocked
    target = PersonTarget()
    mothers = (PersonStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personStateEvent",
        "event": "person unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person unlocked event",
        "classDescription": "class contained all basic information/functinality of a person unlocked event"
    }
