"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.bytesLogFileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileManipulationError
    target = BytesLogFileTarget()
