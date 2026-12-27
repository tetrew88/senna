"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileLifeCycleErrors.failedInitializeEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeEncryptedConfigFile
    target = EncryptedConfigFileTarget()
