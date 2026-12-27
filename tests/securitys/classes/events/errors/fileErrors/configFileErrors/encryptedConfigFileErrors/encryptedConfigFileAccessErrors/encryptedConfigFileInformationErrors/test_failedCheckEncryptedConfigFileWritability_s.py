"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedCheckEncryptedConfigFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedConfigFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedConfigFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedConfigFileWritability
    target = EncryptedConfigFileTarget()
