"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileOperationErrors.encryptedLogFileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileOperationError
    target = EncryptedLogFileTarget()
