"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.failedCheckEncryptedConfigFileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedConfigFileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedConfigFileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedConfigFileConformity
    target = EncryptedConfigFileTarget()
