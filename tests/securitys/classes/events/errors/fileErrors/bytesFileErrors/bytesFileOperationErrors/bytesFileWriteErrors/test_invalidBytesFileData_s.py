"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileWriteErrors.invalidBytesFileData import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidBytesFileData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidBytesFileData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidBytesFileData
    target = BytesFileTarget()
