"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.failedLoadEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedLoadEncryptedFile, FailedLoadLogFile, EncryptedLogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "encryptedLogFileStorageError",
        "event": "failed load encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed load encrypted log file error"
    }
