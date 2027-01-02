"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessUnlocked
    target = PersonAccessTarget()
    mothers = (PersonAccessStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAccessStateEvent",
        "event": "person access unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access unlocked event",
        "classDescription": "class contained all basic information/functinality of a person access unlocked event"
    }
