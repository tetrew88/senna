"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileReadability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedFileReadability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedFileReadability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedFileReadability
    target = EncryptedFileTarget()
