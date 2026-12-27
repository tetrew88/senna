"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileExecutability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedFileExecutability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedFileExecutability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedFileExecutability
    target = EncryptedFileTarget()
