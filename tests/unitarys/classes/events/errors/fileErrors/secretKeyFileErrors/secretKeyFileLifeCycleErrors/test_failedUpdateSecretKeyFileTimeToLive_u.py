"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedUpdateSecretKeyFileTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSecretKeyFileTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSecretKeyFileTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSecretKeyFileTimeToLive
    target = SecretKeyFileTarget()
    mothers = (FailedUpdateFileTimeToLive, SecretKeyFileLifeCycleError)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleError",
        "event": "failed update secret key file time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update secret key file time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update secret key file time to live error"
    }
