"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.invalidEncryptedConfigFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidEncryptedConfigFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidEncryptedConfigFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidEncryptedConfigFileChecksum
    target = EncryptedConfigFileTarget()
