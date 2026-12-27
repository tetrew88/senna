"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedFileWritability
    target = EncryptedFileTarget()
