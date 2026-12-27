"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedDisableEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableEncryptedConfigFile
    target = EncryptedConfigFileTarget()
