"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.invalidEncryptedFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidEncryptedFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidEncryptedFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidEncryptedFileChecksum
    target = EncryptedFileTarget()
    mothers = (InvalidFileChecksum, EncryptedFileAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "encryptedFileAccessError",
        "event": "invalid encrypted file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid encrypted file checksum error",
        "classDescription": "class contained all basic information/functinality of a invalid encrypted file checksum error"
    }
