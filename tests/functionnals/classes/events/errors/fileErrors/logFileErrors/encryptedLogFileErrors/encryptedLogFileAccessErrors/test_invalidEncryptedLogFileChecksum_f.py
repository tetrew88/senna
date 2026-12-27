"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.encryptedLogFileErrors.encryptedLogFileAccessErrors.invalidEncryptedLogFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidEncryptedLogFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidEncryptedLogFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidEncryptedLogFileChecksum
    target = EncryptedLogFileTarget()
