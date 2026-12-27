"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileWriteErrors.encryptedLogFileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileWriteError
    target = EncryptedLogFileTarget()
