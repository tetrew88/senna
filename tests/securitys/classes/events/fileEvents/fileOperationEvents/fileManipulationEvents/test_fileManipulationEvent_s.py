"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileManipulationEvent
    target = FileTarget()
