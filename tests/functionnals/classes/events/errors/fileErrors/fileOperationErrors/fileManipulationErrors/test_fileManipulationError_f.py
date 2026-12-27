"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileManipulationErrors.fileManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileManipulationError
    target = FileTarget()
