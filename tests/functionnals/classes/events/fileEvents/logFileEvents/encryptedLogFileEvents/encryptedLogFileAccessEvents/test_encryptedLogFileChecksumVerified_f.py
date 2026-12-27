"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileChecksumVerified
    target = EncryptedLogFileTarget()
