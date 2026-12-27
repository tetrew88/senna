"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileManipulationErrors.failedCopyEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyEncryptedFile
    target = EncryptedFileTarget()
