"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileCompleteness import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedConfigFileCompleteness_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedConfigFileCompleteness

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedConfigFileCompleteness
    target = EncryptedConfigFileTarget()
