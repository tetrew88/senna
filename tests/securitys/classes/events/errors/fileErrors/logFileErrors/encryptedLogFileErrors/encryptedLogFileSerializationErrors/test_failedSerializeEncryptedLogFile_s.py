"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileSerializationErrors.failedSerializeEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeEncryptedLogFile
    target = EncryptedLogFileTarget()
