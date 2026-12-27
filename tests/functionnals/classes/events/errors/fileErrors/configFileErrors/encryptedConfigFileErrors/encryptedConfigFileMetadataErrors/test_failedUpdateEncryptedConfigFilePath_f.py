"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.failedUpdateEncryptedConfigFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedConfigFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedConfigFilePath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedConfigFilePath
    target = EncryptedConfigFileTarget()
