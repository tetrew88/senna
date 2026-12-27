"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStorageErrors.encryptedLogFileStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileStorageError
    target = EncryptedLogFileTarget()
