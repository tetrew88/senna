"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAuthorizationActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAuthorizationActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAuthorizationActiveError
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAuthorizationStateError",
        "event": "person authorization active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of person authorization active error",
        "classDescription": "class contained all basic information/functinality of a person authorization active error"
    }
