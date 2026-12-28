"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedLockSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedLockFile, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyFileStateError",
        "event": "failed lock secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed lock secret key file error"
    }
