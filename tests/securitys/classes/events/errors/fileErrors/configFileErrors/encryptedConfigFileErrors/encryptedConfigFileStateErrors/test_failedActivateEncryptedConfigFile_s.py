"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedActivateEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateEncryptedConfigFile
    target = EncryptedConfigFileTarget()
