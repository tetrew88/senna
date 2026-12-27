"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.failedComputeEncryptedFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedComputeEncryptedFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedComputeEncryptedFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedComputeEncryptedFileChecksum
    target = EncryptedFileTarget()
