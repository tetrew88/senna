"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileComparisonErrors.failedCheckEncryptedFileEquality import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedFileEquality_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedFileEquality

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEncryptedFileEquality
    target = EncryptedFileTarget()
