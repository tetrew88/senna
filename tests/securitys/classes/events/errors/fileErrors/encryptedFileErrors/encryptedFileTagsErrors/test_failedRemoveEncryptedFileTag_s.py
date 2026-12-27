"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileTagsErrors.failedRemoveEncryptedFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveEncryptedFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveEncryptedFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveEncryptedFileTag
    target = EncryptedFileTarget()
