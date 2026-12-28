"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedResetSecretKeyFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetSecretKeyFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetSecretKeyFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetSecretKeyFileTimeToLive
    target = SecretKeyFileTarget()
    mothers = (FailedResetFileTimeToLive, SecretKeyFileLifeCycleError)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleError",
        "event": "failed reset secret key file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset secret key file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset secret key file time to live error"
    }
