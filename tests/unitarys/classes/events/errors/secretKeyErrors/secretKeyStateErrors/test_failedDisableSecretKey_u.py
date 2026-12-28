"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedDisableSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyStateError",
        "event": "failed disable secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable secret key error",
        "classDescription": "class contained all basic information/functinality of a failed disable secret key error"
    }
