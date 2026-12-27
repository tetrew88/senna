"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.encryptedFileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedFileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedFileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedFileStorageError
    target = EncryptedFileTarget()
    mothers = (FileStorageError, EncryptedFileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "encryptedFileStorageError",
        "event": "encrypted file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted file storage error",
        "classDescription": "class contained all basic information/functinality of all encrypted file storage error of the core"
    }
