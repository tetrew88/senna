"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileOperationError
    target = BytesLogFileTarget()
