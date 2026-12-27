"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileMoved
    target = FileTarget()
