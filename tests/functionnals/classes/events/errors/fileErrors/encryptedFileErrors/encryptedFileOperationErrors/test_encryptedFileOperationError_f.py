"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileOperationError
    target = EncryptedFileTarget()
