"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileActiveError
    target = EncryptedConfigFileTarget()
