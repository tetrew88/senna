"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileManipulationErrors.jsonFileManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileManipulationError
    target = JsonFileTarget()
