"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.failedRegisterEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterEncryptedFile
    target = EncryptedFileTarget()
