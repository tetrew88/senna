"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.failedChangePersonAuthorizationState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangePersonAuthorizationState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangePersonAuthorizationState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangePersonAuthorizationState
    target = PersonAuthorizationTarget()
    mothers = (PersonAuthorizationStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "personAuthorizationStateError",
        "event": "failed change person authorization state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change person authorization state error",
        "classDescription": "class contained all basic information/functinality of a failed change person authorization state error"
    }
