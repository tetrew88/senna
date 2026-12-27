"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileDeleted
    target = FileTarget()
