"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFileExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedFileExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedFileExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedFileExtraData
    target = EncryptedFileTarget()
