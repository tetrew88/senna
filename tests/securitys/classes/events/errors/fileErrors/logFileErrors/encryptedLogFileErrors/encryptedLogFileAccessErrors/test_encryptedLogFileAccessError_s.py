"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileAccessError
    target = EncryptedLogFileTarget()
