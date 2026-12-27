"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileWriteErrors.failedWriteEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteEncryptedFile
    target = EncryptedFileTarget()
