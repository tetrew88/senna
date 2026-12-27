"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileOperationErrors.encryptedFileWriteErrors.invalidEncryptedFileData import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidEncryptedFileData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidEncryptedFileData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidEncryptedFileData
    target = EncryptedFileTarget()
