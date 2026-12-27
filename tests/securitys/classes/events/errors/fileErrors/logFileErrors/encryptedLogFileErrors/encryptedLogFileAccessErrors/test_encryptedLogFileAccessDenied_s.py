"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.encryptedLogFileAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileAccessDenied
    target = EncryptedLogFileTarget()
