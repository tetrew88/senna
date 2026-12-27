"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileManipulationErrors.failedMoveEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveEncryptedFile
    target = EncryptedFileTarget()
