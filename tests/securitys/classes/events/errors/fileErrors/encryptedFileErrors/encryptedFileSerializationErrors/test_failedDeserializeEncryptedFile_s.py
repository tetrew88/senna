"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileSerializationErrors.failedDeserializeEncryptedFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeEncryptedFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeEncryptedFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeEncryptedFile
    target = EncryptedFileTarget()
