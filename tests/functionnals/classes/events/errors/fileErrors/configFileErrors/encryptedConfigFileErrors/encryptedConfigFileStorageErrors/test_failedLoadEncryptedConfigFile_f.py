"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStorageErrors.failedLoadEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadEncryptedConfigFile
    target = EncryptedConfigFileTarget()
