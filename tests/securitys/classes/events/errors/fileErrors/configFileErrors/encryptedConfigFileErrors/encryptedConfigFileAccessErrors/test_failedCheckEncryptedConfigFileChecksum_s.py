"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.failedCheckEncryptedConfigFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedConfigFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedConfigFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedConfigFileChecksum
    target = EncryptedConfigFileTarget()
