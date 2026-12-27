"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileOperationError
    target = BytesFileTarget()
