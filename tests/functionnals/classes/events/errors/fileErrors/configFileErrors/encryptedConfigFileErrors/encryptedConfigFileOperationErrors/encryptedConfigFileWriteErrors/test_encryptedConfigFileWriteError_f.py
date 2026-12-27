"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.encryptedConfigFileErrors.encryptedConfigFileOperationErrors.encryptedConfigFileWriteErrors.encryptedConfigFileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedConfigFileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedConfigFileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedConfigFileWriteError
    target = EncryptedConfigFileTarget()
