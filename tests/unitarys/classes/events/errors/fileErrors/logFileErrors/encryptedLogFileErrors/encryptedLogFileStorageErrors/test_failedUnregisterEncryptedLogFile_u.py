"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.failedUnregisterEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedUnregisterEncryptedFile, FailedUnregisterLogFile, EncryptedLogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "encryptedLogFileStorageError",
        "event": "failed unregister encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed unregister encrypted log file error"
    }
