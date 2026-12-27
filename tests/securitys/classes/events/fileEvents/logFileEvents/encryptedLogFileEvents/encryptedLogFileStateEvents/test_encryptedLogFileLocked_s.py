"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileLocked
    target = EncryptedLogFileTarget()
