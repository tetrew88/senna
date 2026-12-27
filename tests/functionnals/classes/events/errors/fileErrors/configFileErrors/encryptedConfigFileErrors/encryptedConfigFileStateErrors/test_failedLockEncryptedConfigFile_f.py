"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedLockEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockEncryptedConfigFile
    target = EncryptedConfigFileTarget()
