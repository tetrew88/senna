"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.encryptedFileEvents.encryptedFileOperationEvents.encryptedFileManipulationEvents.encryptedFileManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_encryptedFileManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptedFileManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EncryptedFileManipulationEvent
    target = EncryptedFileTarget()
