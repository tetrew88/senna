"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.bytesConfigFileManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileManipulationError
    target = BytesConfigFileTarget()
