"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileEncryption import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedLogFileEncryption_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedLogFileEncryption

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedLogFileEncryption
    target = EncryptedLogFileTarget()
    mothers = (FailedCheckEncryptedFileEncryption, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed check encrypted log file encryption",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted log file encryption error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted log file encryption error"
    }
