"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileSerializationErrors.failedDeserializeEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeEncryptedFile
    target = EncryptedFileTarget()
