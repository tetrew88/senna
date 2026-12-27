"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileInformationErrors.failedCheckEncryptedLogFileValidity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedLogFileValidity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedLogFileValidity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedLogFileValidity
    target = EncryptedLogFileTarget()
    mothers = (FailedCheckLogFileValidity, EncryptedLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "encryptedLogFileInformationError",
        "event": "failed check encrypted log file validity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted log file validity error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted log file validity error"
    }
