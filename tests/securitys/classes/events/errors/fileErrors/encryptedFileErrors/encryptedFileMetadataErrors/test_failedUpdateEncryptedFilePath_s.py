"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileMetadataErrors.failedUpdateEncryptedFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedFilePath
    target = EncryptedFileTarget()
