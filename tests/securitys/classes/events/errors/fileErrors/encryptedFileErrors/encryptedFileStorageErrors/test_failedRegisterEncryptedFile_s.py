"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.failedRegisterEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterEncryptedFile
    target = EncryptedFileTarget()
