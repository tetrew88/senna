"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileOperationError
    target = BytesFileTarget()
