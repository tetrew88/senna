"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileManipulationErrors.fileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileManipulationError
    target = FileTarget()
