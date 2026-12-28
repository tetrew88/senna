"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedLockSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyStateError",
        "event": "failed lock secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock secret key error",
        "classDescription": "class contained all basic information/functinality of a failed lock secret key error"
    }
