"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileWriteErrors.bytesFileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileWriteError
    target = BytesFileTarget()
