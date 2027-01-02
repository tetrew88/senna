"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedUpdatePersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleError,)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleError",
        "event": "failed update person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed update person authorization error"
    }
