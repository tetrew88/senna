"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileManipulationErrors.jsonFileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileManipulationError
    target = JsonFileTarget()
