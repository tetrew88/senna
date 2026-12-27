"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileTagsErrors.failedUpdateEncryptedFileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedFileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedFileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedFileTags
    target = EncryptedFileTarget()
