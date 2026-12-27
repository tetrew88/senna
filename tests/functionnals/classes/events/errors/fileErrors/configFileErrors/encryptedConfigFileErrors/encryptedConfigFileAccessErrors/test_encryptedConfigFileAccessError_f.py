"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileAccessError
    target = EncryptedConfigFileTarget()
