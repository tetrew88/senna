"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileExecutability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedConfigFileExecutability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedConfigFileExecutability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedConfigFileExecutability
    target = EncryptedConfigFileTarget()
