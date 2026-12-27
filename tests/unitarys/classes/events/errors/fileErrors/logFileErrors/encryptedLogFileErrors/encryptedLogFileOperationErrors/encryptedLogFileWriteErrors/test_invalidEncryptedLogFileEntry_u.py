"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileWriteErrors.invalidEncryptedLogFileEntry import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidEncryptedLogFileEntry_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidEncryptedLogFileEntry

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidEncryptedLogFileEntry
    target = EncryptedLogFileTarget()
    mothers = (InvalidEncryptedFileData, InvalidLogFileEntry, EncryptedLogFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "encryptedLogFileWriteError",
        "event": "invalid encrypted log file entry",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid encrypted log file entry error",
        "classDescription": "class contained all basic information/functinality of a invalid encrypted log file entry error"
    }
