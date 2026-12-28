"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedChangeSecretKeyState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSecretKeyState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSecretKeyState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSecretKeyState
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "secretKeyStateError",
        "event": "failed change secret key state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change secret key state error",
        "classDescription": "class contained all basic information/functinality of a failed change secret key state error"
    }
