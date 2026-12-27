"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileManipulationErrors.failedCopyEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedCopyFile, EncryptedFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "encryptedFileManipulationError",
        "event": "failed copy encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed copy encrypted file error"
    }
