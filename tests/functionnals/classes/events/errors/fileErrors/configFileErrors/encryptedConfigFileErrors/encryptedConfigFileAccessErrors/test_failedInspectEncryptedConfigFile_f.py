"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.failedInspectEncryptedConfigFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectEncryptedConfigFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectEncryptedConfigFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectEncryptedConfigFile
    target = EncryptedConfigFileTarget()
