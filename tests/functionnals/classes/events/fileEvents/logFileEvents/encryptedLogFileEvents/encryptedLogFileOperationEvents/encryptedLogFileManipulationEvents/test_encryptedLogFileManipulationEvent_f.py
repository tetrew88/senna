"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.encryptedLogFileEvents.encryptedLogFileOperationEvents.encryptedLogFileManipulationEvents.encryptedLogFileManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedLogFileManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedLogFileManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedLogFileManipulationEvent
    target = EncryptedLogFileTarget()
