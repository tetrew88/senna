"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationOperationErrors.failedChangePersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationOperationError,)
    defaultValues = {
        "changedPersonAuthorizationInformation": "",
        "changedPersonAuthorizationState": "",
        "personAuthorizationAction": "changeAccess",
        "eventType": "personAuthorizationOperationError",
        "event": "failed change person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed change person authorization error"
    }
