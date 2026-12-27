"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileWriteErrors.bytesFileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileWriteError
    target = BytesFileTarget()
