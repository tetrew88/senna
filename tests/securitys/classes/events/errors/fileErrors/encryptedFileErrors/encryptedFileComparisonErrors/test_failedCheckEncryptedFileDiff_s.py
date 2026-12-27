"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileComparisonErrors.failedCheckEncryptedFileDiff import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedFileDiff_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedFileDiff

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedFileDiff
    target = EncryptedFileTarget()
