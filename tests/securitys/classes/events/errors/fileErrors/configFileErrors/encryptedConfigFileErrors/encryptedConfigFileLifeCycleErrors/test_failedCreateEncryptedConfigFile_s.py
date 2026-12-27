"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedCreateEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateEncryptedConfigFile
    target = EncryptedConfigFileTarget()
