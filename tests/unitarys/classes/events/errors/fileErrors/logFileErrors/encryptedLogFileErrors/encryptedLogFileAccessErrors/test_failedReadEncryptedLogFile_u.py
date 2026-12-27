"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.failedReadEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedReadEncryptedFile, FailedReadLogFile, EncryptedLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "encryptedLogFileAccessError",
        "event": "failed read encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed read encrypted log file error"
    }
