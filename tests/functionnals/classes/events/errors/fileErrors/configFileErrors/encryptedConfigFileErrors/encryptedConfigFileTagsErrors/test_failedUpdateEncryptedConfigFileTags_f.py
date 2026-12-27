"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileTagsErrors.failedUpdateEncryptedConfigFileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedConfigFileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedConfigFileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedConfigFileTags
    target = EncryptedConfigFileTarget()
