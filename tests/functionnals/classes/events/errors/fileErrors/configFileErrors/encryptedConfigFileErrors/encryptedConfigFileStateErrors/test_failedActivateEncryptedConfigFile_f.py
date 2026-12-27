"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedActivateEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateEncryptedConfigFile
    target = EncryptedConfigFileTarget()
