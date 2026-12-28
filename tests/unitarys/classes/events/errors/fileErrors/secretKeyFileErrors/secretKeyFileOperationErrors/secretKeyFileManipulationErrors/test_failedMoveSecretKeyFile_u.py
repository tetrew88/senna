"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileManipulationErrors.failedMoveSecretKeyFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveSecretKeyFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveSecretKeyFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveSecretKeyFile
    target = SecretKeyFileTarget()
    mothers = (FailedMoveFile, SecretKeyFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "secretKeyFileManipulationError",
        "event": "failed move secret key file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move secret key file error",
        "classDescription": "class contained all basic information/functinality of a failed move secret key file error"
    }
