"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.failedInspectEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (FailedInspectEncryptedFile, FailedInspectLogFile, EncryptedLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "encryptedLogFileAccessError",
        "event": "failed inspect encrypted log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect encrypted log file error"
    }
