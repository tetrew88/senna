"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileMoved
    target = EncryptedLogFileTarget()
