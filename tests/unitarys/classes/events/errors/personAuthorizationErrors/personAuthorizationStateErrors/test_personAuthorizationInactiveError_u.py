"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationInactiveError
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAuthorizationStateError",
        "event": "person authorization inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person authorization inactive error",
        "classDescription": "class contained all basic information/functinality of a person authorization inactive error"
    }
