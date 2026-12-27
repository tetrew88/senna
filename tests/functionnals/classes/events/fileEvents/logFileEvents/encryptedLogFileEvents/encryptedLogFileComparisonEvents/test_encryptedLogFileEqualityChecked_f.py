"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileComparisonEvents.encryptedLogFileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileEqualityChecked
    target = EncryptedLogFileTarget()
