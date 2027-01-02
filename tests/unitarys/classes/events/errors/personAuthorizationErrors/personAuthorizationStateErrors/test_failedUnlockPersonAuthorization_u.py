"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedUnlockPersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockPersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockPersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockPersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAuthorizationStateError",
        "event": "failed unlock person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed unlock person authorization error"
    }
