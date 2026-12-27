"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileOperationError
    target = EncryptedConfigFileTarget()
