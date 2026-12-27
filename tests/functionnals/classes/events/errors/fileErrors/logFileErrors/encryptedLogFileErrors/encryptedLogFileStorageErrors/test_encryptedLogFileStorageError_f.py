"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.encryptedLogFileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileStorageError
    target = EncryptedLogFileTarget()
