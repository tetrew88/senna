"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileManipulationErrors.failedRenameEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameEncryptedFile
    target = EncryptedFileTarget()
