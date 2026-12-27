"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileManipulationErrors.failedDeleteEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteEncryptedFile
    target = EncryptedFileTarget()
