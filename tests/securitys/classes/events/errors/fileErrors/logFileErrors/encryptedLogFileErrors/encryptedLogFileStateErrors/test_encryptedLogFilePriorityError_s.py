"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFilePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFilePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFilePriorityError
    target = EncryptedLogFileTarget()
