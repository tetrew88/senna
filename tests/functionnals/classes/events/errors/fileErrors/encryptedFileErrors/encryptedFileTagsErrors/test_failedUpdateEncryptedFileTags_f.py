"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileTagsErrors.failedUpdateEncryptedFileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedFileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedFileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedFileTags
    target = EncryptedFileTarget()
