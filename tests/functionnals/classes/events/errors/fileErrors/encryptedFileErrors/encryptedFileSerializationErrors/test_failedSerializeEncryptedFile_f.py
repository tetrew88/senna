"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileSerializationErrors.failedSerializeEncryptedFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeEncryptedFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeEncryptedFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeEncryptedFile
    target = EncryptedFileTarget()
