"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationUnlocked
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAuthorizationStateEvent",
        "event": "person authorization unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization unlocked event",
        "classDescription": "class contained all basic information/functinality of a person authorization unlocked event"
    }
