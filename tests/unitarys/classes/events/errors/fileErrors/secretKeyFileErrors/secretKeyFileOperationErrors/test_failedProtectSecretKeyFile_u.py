"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.failedProtectSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedProtectSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedProtectSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedProtectSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (SecretKeyFileOperationError,)
    defaultValues = {
        "fileAction": "protect",
        "eventType": "secretKeyFileOperationError",
        "event": "failed protect secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed protect secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed protect secret key file error"
    }
