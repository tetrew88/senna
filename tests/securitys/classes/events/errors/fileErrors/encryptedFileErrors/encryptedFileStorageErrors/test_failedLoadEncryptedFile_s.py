"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.failedLoadEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadEncryptedFile
    target = EncryptedFileTarget()
