"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.invalidEncryptedConfigFileChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidEncryptedConfigFileChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidEncryptedConfigFileChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidEncryptedConfigFileChecksum
    target = EncryptedConfigFileTarget()
    mothers = (InvalidEncryptedFileChecksum, InvalidConfigFileChecksum, EncryptedConfigFileAccessError)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "encryptedConfigFileAccessError",
        "event": "invalid encrypted config file checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid encrypted config file checksum error",
        "classDescription": "class contained all basic information/functinality of a invalid encrypted config file checksum error"
    }
