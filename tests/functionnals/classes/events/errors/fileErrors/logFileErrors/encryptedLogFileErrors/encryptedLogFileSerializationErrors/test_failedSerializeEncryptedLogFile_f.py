"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileSerializationErrors.failedSerializeEncryptedLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeEncryptedLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeEncryptedLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeEncryptedLogFile
    target = EncryptedLogFileTarget()
