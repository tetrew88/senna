"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.encryptedFileErrors.encryptedFileAccessErrors.encryptedFileInformationErrors.failedCheckEncryptedFileSymlink import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEncryptedFileSymlink_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEncryptedFileSymlink

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEncryptedFileSymlink
    target = EncryptedFileTarget()
