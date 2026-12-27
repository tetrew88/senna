"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.encryptedLogFileStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_encryptedLogFileStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EncryptedLogFileStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EncryptedLogFileStorageError
    target = EncryptedLogFileTarget()
    mothers = (EncryptedFileStorageError, LogFileStorageError, EncryptedLogFileError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "encryptedLogFileStorageError",
        "event": "encrypted log file storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of encrypted log file storage error",
        "classDescription": "class contained all basic information/functinality of all encrypted log file storage error of the core"
    }
