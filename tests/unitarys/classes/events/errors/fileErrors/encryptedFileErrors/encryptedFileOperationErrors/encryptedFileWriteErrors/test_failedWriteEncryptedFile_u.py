"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileWriteErrors.failedWriteEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedWriteFile, EncryptedFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "encryptedFileWriteError",
        "event": "failed write encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed write encrypted file error"
    }
