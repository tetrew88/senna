"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileStateErrors.encryptedConfigFileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileLockedError
    target = EncryptedConfigFileTarget()
