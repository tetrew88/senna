"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileComparisonErrors.failedCheckEncryptedFileEquality import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedFileEquality_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedFileEquality

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedFileEquality
    target = EncryptedFileTarget()
