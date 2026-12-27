"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileNotFound
    target = EncryptedFileTarget()
