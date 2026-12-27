"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileStateEvents.encryptedLogFilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFilePriorityChanged
    target = EncryptedLogFileTarget()
