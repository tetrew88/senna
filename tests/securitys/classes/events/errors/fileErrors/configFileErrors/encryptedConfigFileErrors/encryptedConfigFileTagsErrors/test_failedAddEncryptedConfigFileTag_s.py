"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileTagsErrors.failedAddEncryptedConfigFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddEncryptedConfigFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddEncryptedConfigFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddEncryptedConfigFileTag
    target = EncryptedConfigFileTarget()
