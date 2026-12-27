"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileOperationEvents.fileManipulationEvents.fileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileRenamed
    target = FileTarget()
