"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.failedUnregisterEncryptedFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterEncryptedFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterEncryptedFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterEncryptedFile
    target = EncryptedFileTarget()
    mothers = (FailedUnregisterFile, EncryptedFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "encryptedFileStorageError",
        "event": "failed unregister encrypted file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister encrypted file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister encrypted file error"
    }
