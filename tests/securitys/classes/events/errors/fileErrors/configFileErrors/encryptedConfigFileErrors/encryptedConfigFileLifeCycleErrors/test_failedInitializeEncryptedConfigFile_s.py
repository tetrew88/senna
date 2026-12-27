"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedInitializeEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeEncryptedConfigFile
    target = EncryptedConfigFileTarget()
