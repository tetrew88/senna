"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.failedComputeEncryptedConfigFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedComputeEncryptedConfigFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedComputeEncryptedConfigFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedComputeEncryptedConfigFileChecksum
    target = EncryptedConfigFileTarget()
