"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedUpdateSecretKeyTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyTimeToLive
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleError,)
    defaultValues = {
        "eventType": "secretKeyLifeCycleError",
        "event": "failed update secret key time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key time to live error"
    }
