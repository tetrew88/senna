"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileWriteErrors.failedWriteSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedWriteFile, SecretKeyFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "secretKeyFileWriteError",
        "event": "failed write secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed write secret key file error"
    }
