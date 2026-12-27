"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileManipulationErrors.failedDeleteEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedDeleteFile, EncryptedFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "encryptedFileManipulationError",
        "event": "failed delete encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed delete encrypted file error"
    }
