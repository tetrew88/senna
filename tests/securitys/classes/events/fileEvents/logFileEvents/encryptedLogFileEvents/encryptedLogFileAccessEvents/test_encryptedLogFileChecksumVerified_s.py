"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileChecksumVerified
    target = EncryptedLogFileTarget()
