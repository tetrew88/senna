"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileSerializationErrors.failedDeserializeEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeEncryptedLogFile
    target = EncryptedLogFileTarget()
