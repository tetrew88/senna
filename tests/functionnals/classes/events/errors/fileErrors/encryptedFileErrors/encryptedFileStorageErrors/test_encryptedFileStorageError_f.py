"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileStorageErrors.encryptedFileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileStorageError
    target = EncryptedFileTarget()
