"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedUnlockEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockEncryptedFile
    target = EncryptedFileTarget()
