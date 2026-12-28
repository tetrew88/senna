"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedActivateSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyStateError",
        "event": "failed activate secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate secret key error",
        "classDescription": "class contained all basic information/functinality of a failed activate secret key error"
    }
