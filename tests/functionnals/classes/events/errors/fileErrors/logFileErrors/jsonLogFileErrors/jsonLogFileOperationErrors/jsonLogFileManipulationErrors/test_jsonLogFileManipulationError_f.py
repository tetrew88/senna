"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.jsonLogFileManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileManipulationError
    target = JsonLogFileTarget()
