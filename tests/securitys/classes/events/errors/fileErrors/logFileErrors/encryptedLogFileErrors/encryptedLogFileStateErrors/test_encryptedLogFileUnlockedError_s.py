"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileUnlockedError
    target = EncryptedLogFileTarget()
