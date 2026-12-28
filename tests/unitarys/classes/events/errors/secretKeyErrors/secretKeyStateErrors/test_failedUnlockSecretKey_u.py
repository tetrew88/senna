"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedUnlockSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyStateError",
        "event": "failed unlock secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock secret key error",
        "classDescription": "class contained all basic information/functinality of a failed unlock secret key error"
    }
