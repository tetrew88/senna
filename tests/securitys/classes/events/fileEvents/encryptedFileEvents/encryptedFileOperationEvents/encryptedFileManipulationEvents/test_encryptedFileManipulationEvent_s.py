"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileManipulationEvents.encryptedFileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_encryptedFileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EncryptedFileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EncryptedFileManipulationEvent
    target = EncryptedFileTarget()
