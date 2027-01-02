"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedCreatePersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreatePersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreatePersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreatePersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleError,)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleError",
        "event": "failed create person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed create person authorization error"
    }
