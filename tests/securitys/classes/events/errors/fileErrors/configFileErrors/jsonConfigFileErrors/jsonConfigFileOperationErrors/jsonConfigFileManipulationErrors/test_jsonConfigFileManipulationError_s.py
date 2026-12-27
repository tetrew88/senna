"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.jsonConfigFileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileManipulationError
    target = JsonConfigFileTarget()
