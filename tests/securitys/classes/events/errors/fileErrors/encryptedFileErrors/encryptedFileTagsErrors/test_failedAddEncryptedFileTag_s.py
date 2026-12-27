"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileTagsErrors.failedAddEncryptedFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddEncryptedFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddEncryptedFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddEncryptedFileTag
    target = EncryptedFileTarget()
