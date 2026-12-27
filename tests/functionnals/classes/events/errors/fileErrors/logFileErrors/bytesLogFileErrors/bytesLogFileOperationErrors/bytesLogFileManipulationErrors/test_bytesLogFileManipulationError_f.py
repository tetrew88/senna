"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.bytesLogFileManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileManipulationError
    target = BytesLogFileTarget()
