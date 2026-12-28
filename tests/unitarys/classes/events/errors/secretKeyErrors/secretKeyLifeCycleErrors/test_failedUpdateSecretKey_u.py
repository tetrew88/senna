"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedUpdateSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleError,)
    defaultValues = {
        "eventType": "secretKeyLifeCycleError",
        "event": "failed update secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key error"
    }
