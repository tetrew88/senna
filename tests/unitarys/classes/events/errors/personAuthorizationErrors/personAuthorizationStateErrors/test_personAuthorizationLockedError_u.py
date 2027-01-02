"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationLockedError
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAuthorizationStateError",
        "event": "person authorization locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of person authorization locked error",
        "classDescription": "class contained all basic information/functinality of a person authorization locked error"
    }
