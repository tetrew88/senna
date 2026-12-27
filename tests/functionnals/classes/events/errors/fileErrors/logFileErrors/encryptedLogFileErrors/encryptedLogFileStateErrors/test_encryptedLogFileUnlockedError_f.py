"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileUnlockedError
    target = EncryptedLogFileTarget()
