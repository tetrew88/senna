"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.failedComputeEncryptedConfigFileChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedComputeEncryptedConfigFileChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedComputeEncryptedConfigFileChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedComputeEncryptedConfigFileChecksum
    target = EncryptedConfigFileTarget()
    mothers = (FailedComputeEncryptedFileChecksum, FailedComputeConfigFileChecksum, EncryptedConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "checksum",
        "eventType": "encryptedConfigFileAccessError",
        "event": "failed compute encrypted config file checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed compute encrypted config file checksum error",
        "classDescription": "class contained all basic information/functinality of a failed compute encrypted config file checksum error"
    }
