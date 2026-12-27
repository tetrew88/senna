"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.failedInspectEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectEncryptedConfigFile
    target = EncryptedConfigFileTarget()
