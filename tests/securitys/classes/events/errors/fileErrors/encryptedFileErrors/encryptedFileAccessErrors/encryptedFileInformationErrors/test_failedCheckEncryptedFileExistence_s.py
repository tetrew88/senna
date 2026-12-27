"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileExistence import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedFileExistence_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedFileExistence

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedFileExistence
    target = EncryptedFileTarget()
