"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.invalidEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidEncryptedConfigFile
    target = EncryptedConfigFileTarget()
