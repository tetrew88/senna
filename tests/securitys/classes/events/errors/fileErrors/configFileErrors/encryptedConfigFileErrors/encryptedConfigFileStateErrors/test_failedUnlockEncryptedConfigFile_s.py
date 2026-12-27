"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedUnlockEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockEncryptedConfigFile
    target = EncryptedConfigFileTarget()
