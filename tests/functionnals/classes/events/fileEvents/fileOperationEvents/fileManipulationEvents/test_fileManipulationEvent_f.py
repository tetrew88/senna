"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileManipulationEvent
    target = FileTarget()
