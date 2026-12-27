"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.failedCheckEncryptedLogFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedLogFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedLogFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedLogFileChecksum
    target = EncryptedLogFileTarget()
    mothers = (FailedCheckEncryptedFileChecksum, FailedCheckLogFileChecksum, EncryptedLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "encryptedLogFileAccessError",
        "event": "failed check encrypted log file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted log file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted log file checksum error"
    }
