"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedDisableEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableEncryptedConfigFile
    target = EncryptedConfigFileTarget()
