"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileCopied
    target = EncryptedLogFileTarget()
