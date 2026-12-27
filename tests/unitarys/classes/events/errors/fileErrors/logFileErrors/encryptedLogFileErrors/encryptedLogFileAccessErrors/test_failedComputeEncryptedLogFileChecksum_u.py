"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.failedComputeEncryptedLogFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedComputeEncryptedLogFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedComputeEncryptedLogFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedComputeEncryptedLogFileChecksum
    target = EncryptedLogFileTarget()
    mothers = (FailedComputeEncryptedFileChecksum, FailedComputeLogFileChecksum, EncryptedLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "encryptedLogFileAccessError",
        "event": "failed compute encrypted log file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed compute encrypted log file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed compute encrypted log file checksum error"
    }
