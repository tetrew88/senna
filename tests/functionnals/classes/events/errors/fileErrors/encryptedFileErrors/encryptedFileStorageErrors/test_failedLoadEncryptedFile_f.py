"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.failedLoadEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadEncryptedFile
    target = EncryptedFileTarget()
