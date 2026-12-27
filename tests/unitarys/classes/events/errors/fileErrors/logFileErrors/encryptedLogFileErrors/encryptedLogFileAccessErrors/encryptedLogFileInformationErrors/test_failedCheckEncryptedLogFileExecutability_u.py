"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedLogFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedLogFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedLogFileExecutability
    target = EncryptedLogFileTarget()
    mothers = (FailedCheckEncryptedFileExecutability, FailedCheckLogFileExecutability, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed check encrypted log file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted log file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted log file executability error"
    }
