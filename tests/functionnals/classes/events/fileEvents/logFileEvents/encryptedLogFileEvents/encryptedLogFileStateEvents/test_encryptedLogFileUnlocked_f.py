"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileUnlocked
    target = EncryptedLogFileTarget()
