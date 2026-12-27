"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.jsonLogFileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileManipulationError
    target = JsonLogFileTarget()
