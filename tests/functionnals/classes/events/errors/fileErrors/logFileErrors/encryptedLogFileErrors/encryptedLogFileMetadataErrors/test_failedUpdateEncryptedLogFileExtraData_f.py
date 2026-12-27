"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileMetadataErrors.failedUpdateEncryptedLogFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEncryptedLogFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEncryptedLogFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEncryptedLogFileExtraData
    target = EncryptedLogFileTarget()
