"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFileSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedFileSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedFileSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedFileSourceName
    target = EncryptedFileTarget()
