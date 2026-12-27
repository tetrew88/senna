"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.failedUnregisterEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterEncryptedFile
    target = EncryptedFileTarget()
