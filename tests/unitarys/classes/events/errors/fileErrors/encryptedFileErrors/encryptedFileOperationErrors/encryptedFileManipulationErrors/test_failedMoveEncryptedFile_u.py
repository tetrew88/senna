"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileManipulationErrors.failedMoveEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedMoveFile, EncryptedFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "encryptedFileManipulationError",
        "event": "failed move encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed move encrypted file error"
    }
