"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.configFileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_configFileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ConfigFileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ConfigFileManipulationError
    target = ConfigFileTarget()
