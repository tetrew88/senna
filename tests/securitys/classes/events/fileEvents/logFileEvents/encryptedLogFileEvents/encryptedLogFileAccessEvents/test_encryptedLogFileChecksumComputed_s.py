"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileAccessEvents.encryptedLogFileChecksumComputed import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileChecksumComputed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileChecksumComputed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileChecksumComputed
    target = EncryptedLogFileTarget()
