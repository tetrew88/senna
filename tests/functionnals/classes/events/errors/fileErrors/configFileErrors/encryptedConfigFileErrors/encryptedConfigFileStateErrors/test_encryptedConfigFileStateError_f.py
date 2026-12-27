"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileStateError
    target = EncryptedConfigFileTarget()
