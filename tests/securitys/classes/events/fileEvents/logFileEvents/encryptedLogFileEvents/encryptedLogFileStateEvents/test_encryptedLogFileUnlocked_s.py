"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileUnlocked
    target = EncryptedLogFileTarget()
