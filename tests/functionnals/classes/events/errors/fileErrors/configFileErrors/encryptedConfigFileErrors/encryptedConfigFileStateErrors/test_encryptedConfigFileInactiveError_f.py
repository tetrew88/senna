"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileInactiveError
    target = EncryptedConfigFileTarget()
