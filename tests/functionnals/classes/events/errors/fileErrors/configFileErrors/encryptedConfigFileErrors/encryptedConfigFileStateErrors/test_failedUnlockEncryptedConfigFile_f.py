"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedUnlockEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockEncryptedConfigFile
    target = EncryptedConfigFileTarget()
