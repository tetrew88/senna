"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedChangePersonAuthorizationPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePersonAuthorizationPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePersonAuthorizationPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePersonAuthorizationPriority
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "personAuthorizationStateError",
        "event": "failed change person authorization priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change person authorization priority error",
        "classDescription": "class contained all basic information/functinality of a failed change person authorization priority error"
    }
