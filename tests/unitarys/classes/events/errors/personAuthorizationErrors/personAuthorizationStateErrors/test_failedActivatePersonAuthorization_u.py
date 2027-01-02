"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedActivatePersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivatePersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivatePersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivatePersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "personAuthorizationStateError",
        "event": "failed activate person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed activate person authorization error"
    }
