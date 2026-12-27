"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileReadOnlyError
    target = EncryptedConfigFileTarget()
