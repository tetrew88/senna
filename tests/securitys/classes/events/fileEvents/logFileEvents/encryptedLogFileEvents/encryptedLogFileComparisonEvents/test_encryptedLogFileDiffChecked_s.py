"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileComparisonEvents.encryptedLogFileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileDiffChecked
    target = EncryptedLogFileTarget()
