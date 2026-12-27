"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileMetadataErrors.encryptedConfigFileMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileMetadataError
    target = EncryptedConfigFileTarget()
