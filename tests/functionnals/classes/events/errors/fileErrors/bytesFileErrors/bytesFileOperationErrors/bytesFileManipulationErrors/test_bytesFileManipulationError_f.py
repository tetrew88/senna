"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileManipulationErrors.bytesFileManipulationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileManipulationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileManipulationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileManipulationError
    target = BytesFileTarget()
