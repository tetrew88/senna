"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedLogFileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedLogFileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedLogFileDescription
    target = EncryptedLogFileTarget()
