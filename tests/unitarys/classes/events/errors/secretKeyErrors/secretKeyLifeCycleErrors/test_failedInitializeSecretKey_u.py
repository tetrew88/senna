"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedInitializeSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleError,)
    defaultValues = {
        "eventType": "secretKeyLifeCycleError",
        "event": "failed initialize secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize secret key error",
        "classDescription": "class contained all basic information/functinality of a failed initialize secret key error"
    }
