"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileTagsErrors.failedUpdateEncryptedLogFileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedLogFileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedLogFileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedLogFileTags
    target = EncryptedLogFileTarget()
