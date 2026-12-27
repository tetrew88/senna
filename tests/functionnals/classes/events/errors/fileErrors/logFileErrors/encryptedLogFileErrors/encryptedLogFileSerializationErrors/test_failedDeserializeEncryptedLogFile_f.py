"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileSerializationErrors.failedDeserializeEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeEncryptedLogFile
    target = EncryptedLogFileTarget()
