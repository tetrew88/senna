"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.failedSaveEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveEncryptedFile
    target = EncryptedFileTarget()
