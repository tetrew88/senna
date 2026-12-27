"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedUpdateEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedConfigFile
    target = EncryptedConfigFileTarget()
