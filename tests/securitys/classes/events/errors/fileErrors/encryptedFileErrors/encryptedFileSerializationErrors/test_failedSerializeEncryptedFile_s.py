"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileSerializationErrors.failedSerializeEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeEncryptedFile
    target = EncryptedFileTarget()
