"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.invalidEncryptedLogFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidEncryptedLogFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidEncryptedLogFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidEncryptedLogFileChecksum
    target = EncryptedLogFileTarget()
    mothers = (InvalidEncryptedFileChecksum, InvalidLogFileChecksum, EncryptedLogFileAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "encryptedLogFileAccessError",
        "event": "invalid encrypted log file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid encrypted log file checksum error",
        "classDescription": "class contained all basic information/functinality of a invalid encrypted log file checksum error"
    }
