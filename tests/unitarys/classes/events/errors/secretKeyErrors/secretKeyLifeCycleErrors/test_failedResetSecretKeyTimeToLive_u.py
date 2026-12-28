"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedResetSecretKeyTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetSecretKeyTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetSecretKeyTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetSecretKeyTimeToLive
    target = SecretKeyTarget()
    mothers = (SecretKeyLifeCycleError,)
    defaultValues = {
        "eventType": "secretKeyLifeCycleError",
        "event": "failed reset secret key time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset secret key time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset secret key time to live error"
    }
