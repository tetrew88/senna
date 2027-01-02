"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedDisablePersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisablePersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisablePersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisablePersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "personAuthorizationStateError",
        "event": "failed disable person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed disable person authorization error"
    }
