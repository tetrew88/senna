"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileManipulationErrors.failedDeleteSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedDeleteFile, SecretKeyFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "secretKeyFileManipulationError",
        "event": "failed delete secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed delete secret key file error"
    }
