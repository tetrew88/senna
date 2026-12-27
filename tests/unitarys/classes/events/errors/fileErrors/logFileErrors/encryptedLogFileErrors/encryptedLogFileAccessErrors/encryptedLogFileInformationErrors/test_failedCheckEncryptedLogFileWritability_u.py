"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedLogFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedLogFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedLogFileWritability
    target = EncryptedLogFileTarget()
    mothers = (FailedCheckEncryptedFileWritability, FailedCheckLogFileWritability, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed check encrypted log file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted log file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted log file writability error"
    }
