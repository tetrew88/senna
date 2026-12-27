"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedCloneEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneEncryptedConfigFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneEncryptedConfigFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneEncryptedConfigFile
    target = EncryptedConfigFileTarget()
