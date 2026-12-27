"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileStateErrors.encryptedLogFileStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileStateError
    target = EncryptedLogFileTarget()
