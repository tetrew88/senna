"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileLockedError
    target = EncryptedLogFileTarget()
