"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFileExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEncryptedLogFileExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEncryptedLogFileExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEncryptedLogFileExtraData
    target = EncryptedLogFileTarget()
