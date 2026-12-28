"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileManipulationErrors.failedRenameSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedRenameFile, SecretKeyFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "secretKeyFileManipulationError",
        "event": "failed rename secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed rename secret key file error"
    }
