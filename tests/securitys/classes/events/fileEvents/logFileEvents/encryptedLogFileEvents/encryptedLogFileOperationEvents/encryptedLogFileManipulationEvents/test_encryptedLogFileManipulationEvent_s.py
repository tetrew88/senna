"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedLogFileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedLogFileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedLogFileManipulationEvent
    target = EncryptedLogFileTarget()
