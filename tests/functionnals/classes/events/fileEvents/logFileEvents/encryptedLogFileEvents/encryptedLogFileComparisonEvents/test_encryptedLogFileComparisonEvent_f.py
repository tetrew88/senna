"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileComparisonEvents.encryptedLogFileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileComparisonEvent
    target = EncryptedLogFileTarget()
