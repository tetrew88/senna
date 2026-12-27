"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFileDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedLogFileDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedLogFileDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedLogFileDescription
    target = EncryptedLogFileTarget()
