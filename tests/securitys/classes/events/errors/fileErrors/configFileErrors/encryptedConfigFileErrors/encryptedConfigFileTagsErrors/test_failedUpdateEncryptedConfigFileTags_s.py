"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileTagsErrors.failedUpdateEncryptedConfigFileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedConfigFileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedConfigFileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedConfigFileTags
    target = EncryptedConfigFileTarget()
