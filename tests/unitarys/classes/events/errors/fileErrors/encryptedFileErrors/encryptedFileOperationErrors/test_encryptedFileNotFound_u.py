"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileNotFound
    target = EncryptedFileTarget()
    mothers = (FileNotFound, EncryptedFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedFileOperationError",
        "event": "encrypted file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of encrypted file not found error",
        "classDescription": "class contained all basic information/functinality of an encrypted file not found error"
    }
