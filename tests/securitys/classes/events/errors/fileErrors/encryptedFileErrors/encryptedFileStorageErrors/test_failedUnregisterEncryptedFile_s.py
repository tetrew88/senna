"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.failedUnregisterEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterEncryptedFile
    target = EncryptedFileTarget()
