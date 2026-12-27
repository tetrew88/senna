"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileManipulationErrors.failedRenameEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedRenameFile, EncryptedFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "encryptedFileManipulationError",
        "event": "failed rename encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed rename encrypted file error"
    }
