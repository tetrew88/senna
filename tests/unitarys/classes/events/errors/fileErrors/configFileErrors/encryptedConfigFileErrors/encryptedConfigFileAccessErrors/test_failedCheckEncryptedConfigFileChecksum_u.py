"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.failedCheckEncryptedConfigFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckEncryptedConfigFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckEncryptedConfigFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckEncryptedConfigFileChecksum
    target = EncryptedConfigFileTarget()
    mothers = (FailedCheckEncryptedFileChecksum, FailedCheckConfigFileChecksum, EncryptedConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "encryptedConfigFileAccessError",
        "event": "failed check encrypted config file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check encrypted config file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check encrypted config file checksum error"
    }
