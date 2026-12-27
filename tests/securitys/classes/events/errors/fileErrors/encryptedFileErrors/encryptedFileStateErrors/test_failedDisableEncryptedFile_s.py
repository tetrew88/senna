"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedDisableEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableEncryptedFile
    target = EncryptedFileTarget()
