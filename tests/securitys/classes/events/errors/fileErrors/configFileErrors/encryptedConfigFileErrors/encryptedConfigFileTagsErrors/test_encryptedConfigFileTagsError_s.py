"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileTagsErrors.encryptedConfigFileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileTagsError
    target = EncryptedConfigFileTarget()
