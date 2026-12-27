"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.failedRegisterEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedRegisterEncryptedFile, FailedRegisterLogFile, EncryptedLogFileStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "encryptedLogFileStorageError",
        "event": "failed register encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed register encrypted log file error"
    }
