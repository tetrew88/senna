"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedLogFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedLogFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedLogFileExistence
    target = EncryptedLogFileTarget()
    mothers = (FailedCheckEncryptedFileExistence, FailedCheckLogFileExistence, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed check encrypted log file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted log file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted log file existence error"
    }
