"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileOperationError
    target = EncryptedFileTarget()
