"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.bytesFileManipulationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileManipulationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileManipulationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileManipulationError
    target = BytesFileTarget()
