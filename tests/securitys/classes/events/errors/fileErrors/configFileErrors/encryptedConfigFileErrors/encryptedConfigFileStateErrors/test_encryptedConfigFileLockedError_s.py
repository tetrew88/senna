"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedConfigFileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedConfigFileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedConfigFileLockedError
    target = EncryptedConfigFileTarget()
