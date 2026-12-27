"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedCreateEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateEncryptedConfigFile
    target = EncryptedConfigFileTarget()
