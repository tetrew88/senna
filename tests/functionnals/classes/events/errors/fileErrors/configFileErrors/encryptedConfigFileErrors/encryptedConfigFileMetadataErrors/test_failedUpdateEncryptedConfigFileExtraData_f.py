"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.failedUpdateEncryptedConfigFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedConfigFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedConfigFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedConfigFileExtraData
    target = EncryptedConfigFileTarget()
