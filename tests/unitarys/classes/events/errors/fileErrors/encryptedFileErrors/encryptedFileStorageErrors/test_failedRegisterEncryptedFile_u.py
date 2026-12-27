"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.failedRegisterEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedRegisterFile, EncryptedFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "encryptedFileStorageError",
        "event": "failed register encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed register encrypted file error"
    }
