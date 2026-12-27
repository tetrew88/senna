"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileComparisonEvents.encryptedLogFileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileComparisonEvent
    target = EncryptedLogFileTarget()
