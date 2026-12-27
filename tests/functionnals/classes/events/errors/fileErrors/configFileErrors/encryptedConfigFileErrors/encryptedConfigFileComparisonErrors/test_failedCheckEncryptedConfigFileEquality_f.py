"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileComparisonErrors.failedCheckEncryptedConfigFileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedConfigFileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedConfigFileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEncryptedConfigFileEquality
    target = EncryptedConfigFileTarget()
