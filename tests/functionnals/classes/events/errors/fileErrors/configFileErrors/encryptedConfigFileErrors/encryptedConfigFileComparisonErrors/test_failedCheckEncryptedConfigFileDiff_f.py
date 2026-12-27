"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileComparisonErrors.failedCheckEncryptedConfigFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedConfigFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedConfigFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEncryptedConfigFileDiff
    target = EncryptedConfigFileTarget()
