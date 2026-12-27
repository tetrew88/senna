"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileTagsErrors.failedRemoveEncryptedConfigFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveEncryptedConfigFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveEncryptedConfigFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveEncryptedConfigFileTag
    target = EncryptedConfigFileTarget()
