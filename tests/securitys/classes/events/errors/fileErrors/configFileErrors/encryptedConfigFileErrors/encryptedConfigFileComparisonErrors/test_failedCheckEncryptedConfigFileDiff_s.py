"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileComparisonErrors.failedCheckEncryptedConfigFileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedConfigFileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedConfigFileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedConfigFileDiff
    target = EncryptedConfigFileTarget()
