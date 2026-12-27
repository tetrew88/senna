"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFilePath import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedLogFilePath_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedLogFilePath

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedLogFilePath
    target = EncryptedLogFileTarget()
