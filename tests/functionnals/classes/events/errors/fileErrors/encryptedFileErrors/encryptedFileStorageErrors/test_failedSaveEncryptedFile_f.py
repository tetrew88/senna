"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.failedSaveEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveEncryptedFile
    target = EncryptedFileTarget()
