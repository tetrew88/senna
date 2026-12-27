"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.configFileManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileManipulationError
    target = ConfigFileTarget()
