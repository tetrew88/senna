"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.invalidEncryptedLogFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidEncryptedLogFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidEncryptedLogFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidEncryptedLogFileChecksum
    target = EncryptedLogFileTarget()
