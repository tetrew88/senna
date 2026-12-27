"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileTagsErrors.failedUpdateEncryptedLogFileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedLogFileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedLogFileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedLogFileTags
    target = EncryptedLogFileTarget()
