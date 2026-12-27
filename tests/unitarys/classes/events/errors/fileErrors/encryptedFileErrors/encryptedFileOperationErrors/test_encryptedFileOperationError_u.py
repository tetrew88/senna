"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileOperationError
    target = EncryptedFileTarget()
    mothers = (FileOperationError, EncryptedFileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedFileOperationError",
        "event": "encrypted file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of encrypted file operation error",
        "classDescription": "class contained all basic information/functinality of all encrypted file operation error of the core"
    }
