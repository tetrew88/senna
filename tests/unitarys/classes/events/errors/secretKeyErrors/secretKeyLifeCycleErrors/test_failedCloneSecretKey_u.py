"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedCloneSecretKey import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneSecretKey_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneSecretKey

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneSecretKey
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleError,)
    defaultValues = {
        "eventType": "secretKeyLifeCycleError",
        "event": "failed clone secret key",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone secret key error",
        "classDescription": "class contained all basic information/functinality of a failed clone secret key error"
    }
