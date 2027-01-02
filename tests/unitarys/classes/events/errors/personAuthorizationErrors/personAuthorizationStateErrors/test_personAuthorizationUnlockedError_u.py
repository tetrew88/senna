"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationUnlockedError
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAuthorizationStateError",
        "event": "person authorization unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person authorization unlocked error",
        "classDescription": "class contained all basic information/functinality of a person authorization unlocked error"
    }
