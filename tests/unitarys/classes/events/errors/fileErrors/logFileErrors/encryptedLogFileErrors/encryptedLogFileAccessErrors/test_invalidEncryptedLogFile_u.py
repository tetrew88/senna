"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.invalidEncryptedLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidEncryptedLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidEncryptedLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidEncryptedLogFile
    target = EncryptedLogFileTarget()
    mothers = (InvalidLogFile, EncryptedLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedLogFileAccessError",
        "event": "invalid encrypted log file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid encrypted log file error",
        "classDescription": "class contained all basic information/functinality of a invalid encrypted log file error"
    }
