"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStorageEvents.encryptedLogFileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileSaved
    target = EncryptedLogFileTarget()
