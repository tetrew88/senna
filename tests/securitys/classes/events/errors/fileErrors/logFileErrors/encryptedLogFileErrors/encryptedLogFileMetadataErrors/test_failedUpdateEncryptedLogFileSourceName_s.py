"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFileSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedLogFileSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedLogFileSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedLogFileSourceName
    target = EncryptedLogFileTarget()
