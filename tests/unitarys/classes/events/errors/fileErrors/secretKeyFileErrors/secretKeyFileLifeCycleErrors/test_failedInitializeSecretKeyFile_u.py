"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.failedInitializeSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedInitializeFile, SecretKeyFileLifeCycleError)
    defaultValues = {
        "eventType": "secretKeyFileLifeCycleError",
        "event": "failed initialize secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize secret key file error"
    }
