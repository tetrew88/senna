"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedDisableSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedDisableFile, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "secretKeyFileStateError",
        "event": "failed disable secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed disable secret key file error"
    }
