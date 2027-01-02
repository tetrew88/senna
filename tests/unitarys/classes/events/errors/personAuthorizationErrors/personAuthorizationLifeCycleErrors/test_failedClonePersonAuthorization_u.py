"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedClonePersonAuthorization import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedClonePersonAuthorization_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedClonePersonAuthorization

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedClonePersonAuthorization
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationLifeCycleError,)
    defaultValues = {
        "eventType": "personAuthorizationLifeCycleError",
        "event": "failed clone person authorization",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone person authorization error",
        "classDescription": "class contained all basic information/functinality of a failed clone person authorization error"
    }
