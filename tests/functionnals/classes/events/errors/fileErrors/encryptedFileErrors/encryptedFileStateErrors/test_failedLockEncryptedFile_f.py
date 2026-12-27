"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedLockEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockEncryptedFile
    target = EncryptedFileTarget()
