"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFilePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFilePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFilePriorityError
    target = EncryptedLogFileTarget()
