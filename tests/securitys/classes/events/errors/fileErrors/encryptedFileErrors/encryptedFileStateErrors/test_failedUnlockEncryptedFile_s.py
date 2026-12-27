"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedUnlockEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockEncryptedFile
    target = EncryptedFileTarget()
