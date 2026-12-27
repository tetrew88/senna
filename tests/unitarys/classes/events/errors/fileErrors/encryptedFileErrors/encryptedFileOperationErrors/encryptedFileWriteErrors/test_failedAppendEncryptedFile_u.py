"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileWriteErrors.failedAppendEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAppendEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAppendEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAppendEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedAppendFile, EncryptedFileWriteError)
    defaultValues = {
        "fileAction": "append",
        "eventType": "encryptedFileWriteError",
        "event": "failed append encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed append encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed append encrypted file error"
    }
