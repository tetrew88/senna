"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileDeleted
    target = EncryptedLogFileTarget()
