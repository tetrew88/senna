"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.jsonConfigFileManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileManipulationError
    target = JsonConfigFileTarget()
