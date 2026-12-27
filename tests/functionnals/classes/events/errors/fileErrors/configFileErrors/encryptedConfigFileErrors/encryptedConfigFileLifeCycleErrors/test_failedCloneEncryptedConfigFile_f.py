"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedCloneEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneEncryptedConfigFile
    target = EncryptedConfigFileTarget()
