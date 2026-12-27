"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileWriteErrors.failedAppendEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAppendEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAppendEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAppendEncryptedFile
    target = EncryptedFileTarget()
