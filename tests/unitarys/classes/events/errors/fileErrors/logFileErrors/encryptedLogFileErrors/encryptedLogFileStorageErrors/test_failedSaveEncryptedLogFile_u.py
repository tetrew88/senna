"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.failedSaveEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedSaveEncryptedFile, FailedSaveLogFile, EncryptedLogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "encryptedLogFileStorageError",
        "event": "failed save encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed save encrypted log file error"
    }
