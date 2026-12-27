"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileWriteErrors.invalidEncryptedFileData import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidEncryptedFileData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidEncryptedFileData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidEncryptedFileData
    target = EncryptedFileTarget()
    mothers = (EncryptedFileWriteError,)
    defaultValues = {
        "fileAction": "write",
        "eventType": "encryptedFileWriteError",
        "event": "invalid encrypted file data",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid encrypted file data error",
        "classDescription": "class contained all basic information/functinality of a invalid encrypted file data error"
    }
