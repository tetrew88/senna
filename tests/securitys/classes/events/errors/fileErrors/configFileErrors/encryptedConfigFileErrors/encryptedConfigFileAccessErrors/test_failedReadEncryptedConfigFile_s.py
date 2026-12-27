"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.failedReadEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadEncryptedConfigFile
    target = EncryptedConfigFileTarget()
