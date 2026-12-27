"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileOperationError
    target = BytesLogFileTarget()
