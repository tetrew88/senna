"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileInformationErrors.failedAnalyzeEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAnalyzeEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAnalyzeEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAnalyzeEncryptedConfigFile
    target = EncryptedConfigFileTarget()
