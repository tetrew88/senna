"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileEncryption import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedFileEncryption_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedFileEncryption

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedFileEncryption
    target = EncryptedFileTarget()
