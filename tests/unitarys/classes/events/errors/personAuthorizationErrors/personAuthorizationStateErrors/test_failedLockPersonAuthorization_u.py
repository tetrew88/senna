"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedLockPersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockPersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockPersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockPersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAuthorizationStateError",
        "event": "failed lock person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed lock person authorization error"
    }
