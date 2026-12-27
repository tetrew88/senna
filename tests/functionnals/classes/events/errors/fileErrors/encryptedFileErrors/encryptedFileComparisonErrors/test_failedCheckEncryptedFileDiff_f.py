"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileComparisonErrors.failedCheckEncryptedFileDiff import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedFileDiff_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedFileDiff

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEncryptedFileDiff
    target = EncryptedFileTarget()
