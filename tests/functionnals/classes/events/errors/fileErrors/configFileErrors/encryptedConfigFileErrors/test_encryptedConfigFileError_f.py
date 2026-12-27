"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileError
    target = EncryptedConfigFileTarget()
