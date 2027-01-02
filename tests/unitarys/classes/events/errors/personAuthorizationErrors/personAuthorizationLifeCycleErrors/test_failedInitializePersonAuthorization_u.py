"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedInitializePersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializePersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializePersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializePersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleError,)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleError",
        "event": "failed initialize person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed initialize person authorization error"
    }
