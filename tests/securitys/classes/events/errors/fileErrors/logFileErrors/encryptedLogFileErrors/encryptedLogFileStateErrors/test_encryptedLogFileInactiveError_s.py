"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileInactiveError
    target = EncryptedLogFileTarget()
