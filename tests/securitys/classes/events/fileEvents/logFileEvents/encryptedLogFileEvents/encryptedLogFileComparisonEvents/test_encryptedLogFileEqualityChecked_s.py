"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileComparisonEvents.encryptedLogFileEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileEqualityChecked
    target = EncryptedLogFileTarget()
