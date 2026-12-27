"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileComparisonErrors.failedCheckEncryptedConfigFileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedConfigFileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedConfigFileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedConfigFileEquality
    target = EncryptedConfigFileTarget()
