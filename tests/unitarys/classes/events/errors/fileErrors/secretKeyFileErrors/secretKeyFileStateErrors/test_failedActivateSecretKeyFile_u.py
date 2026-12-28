"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedActivateSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedActivateFile, SecretKeyFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "secretKeyFileStateError",
        "event": "failed activate secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed activate secret key file error"
    }
