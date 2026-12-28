"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileManipulationErrors.failedCopySecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopySecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopySecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopySecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedCopyFile, SecretKeyFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "secretKeyFileManipulationError",
        "event": "failed copy secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed copy secret key file error"
    }
