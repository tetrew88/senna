"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStateErrors.failedDisableEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableEncryptedFile
    target = EncryptedFileTarget()
