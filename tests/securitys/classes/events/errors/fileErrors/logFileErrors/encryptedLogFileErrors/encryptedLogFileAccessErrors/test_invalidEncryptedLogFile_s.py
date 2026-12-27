"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.invalidEncryptedLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidEncryptedLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidEncryptedLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidEncryptedLogFile
    target = EncryptedLogFileTarget()
