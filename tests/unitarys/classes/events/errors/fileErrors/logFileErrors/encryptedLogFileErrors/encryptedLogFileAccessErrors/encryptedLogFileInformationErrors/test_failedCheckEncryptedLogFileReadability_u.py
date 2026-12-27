"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedLogFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedLogFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedLogFileReadability
    target = EncryptedLogFileTarget()
    mothers = (FailedCheckEncryptedFileReadability, FailedCheckLogFileReadability, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed check encrypted log file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted log file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted log file readability error"
    }
