"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedUnlockSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedUnlockFile, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyFileStateError",
        "event": "failed unlock secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed unlock secret key file error"
    }
