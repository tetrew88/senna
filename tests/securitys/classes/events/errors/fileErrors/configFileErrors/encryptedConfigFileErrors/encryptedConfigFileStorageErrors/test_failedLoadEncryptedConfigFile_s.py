"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.failedLoadEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadEncryptedConfigFile
    target = EncryptedConfigFileTarget()
