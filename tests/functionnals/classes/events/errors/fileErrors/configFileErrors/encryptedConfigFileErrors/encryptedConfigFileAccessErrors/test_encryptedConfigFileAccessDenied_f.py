"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileAccessErrors.encryptedConfigFileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileAccessDenied
    target = EncryptedConfigFileTarget()
