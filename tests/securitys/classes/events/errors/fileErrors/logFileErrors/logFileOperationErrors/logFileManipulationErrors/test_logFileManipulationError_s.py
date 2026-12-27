"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.logFileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileManipulationError
    target = LogFileTarget()
