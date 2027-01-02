"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationLocked
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAuthorizationStateEvent",
        "event": "person authorization locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person authorization locked event",
        "classDescription": "class contained all basic information/functinality of a person authorization locked event"
    }
