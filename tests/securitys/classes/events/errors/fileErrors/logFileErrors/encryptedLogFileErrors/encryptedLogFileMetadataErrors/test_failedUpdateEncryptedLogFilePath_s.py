"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedLogFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedLogFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedLogFilePath
    target = EncryptedLogFileTarget()
