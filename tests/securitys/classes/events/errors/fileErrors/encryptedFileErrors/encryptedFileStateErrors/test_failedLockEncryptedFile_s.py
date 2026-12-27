"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedLockEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockEncryptedFile
    target = EncryptedFileTarget()
