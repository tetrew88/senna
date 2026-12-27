"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.failedCheckEncryptedFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedFileChecksum
    target = EncryptedFileTarget()
