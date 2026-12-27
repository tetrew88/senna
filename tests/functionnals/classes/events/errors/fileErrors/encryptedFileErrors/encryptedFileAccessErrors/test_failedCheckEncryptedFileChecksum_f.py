"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.failedCheckEncryptedFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckEncryptedFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckEncryptedFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckEncryptedFileChecksum
    target = EncryptedFileTarget()
