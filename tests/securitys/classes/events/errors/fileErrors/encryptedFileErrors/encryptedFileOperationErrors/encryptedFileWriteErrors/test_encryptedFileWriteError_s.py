"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileWriteErrors.encryptedFileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileWriteError
    target = EncryptedFileTarget()
