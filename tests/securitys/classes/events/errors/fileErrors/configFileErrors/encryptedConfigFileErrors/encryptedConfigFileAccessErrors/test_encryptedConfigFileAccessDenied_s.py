"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileAccessDenied
    target = EncryptedConfigFileTarget()
