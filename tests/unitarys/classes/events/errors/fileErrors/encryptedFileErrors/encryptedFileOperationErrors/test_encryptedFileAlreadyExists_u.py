"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileAlreadyExists
    target = EncryptedFileTarget()
    mothers = (FileAlreadyExists, EncryptedFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "encryptedFileOperationError",
        "event": "encrypted file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of encrypted file already exists error",
        "classDescription": "class contained all basic information/functinality of an encrypted file already exists error"
    }
