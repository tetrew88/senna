"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileWriteErrors.encryptedFileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileWriteError
    target = EncryptedFileTarget()
    mothers = (FileWriteError, EncryptedFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedFileWriteError",
        "event": "encrypted file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted file write error",
        "classDescription": "class contained all basic information/functinality of all encrypted file write error of the core"
    }
