"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileUnlockedError
    target = EncryptedConfigFileTarget()
