"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.failedSaveEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedSaveFile, EncryptedFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "encryptedFileStorageError",
        "event": "failed save encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed save encrypted file error"
    }
