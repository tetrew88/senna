"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.bytesConfigFileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileManipulationError
    target = BytesConfigFileTarget()
