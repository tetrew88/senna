"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedCreateSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleError,)
    defaultValues = {
        "eventType": "secretKeyLifeCycleError",
        "event": "failed create secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create secret key error",
        "classDescription": "class contained all basic information/functinality of a failed create secret key error"
    }
