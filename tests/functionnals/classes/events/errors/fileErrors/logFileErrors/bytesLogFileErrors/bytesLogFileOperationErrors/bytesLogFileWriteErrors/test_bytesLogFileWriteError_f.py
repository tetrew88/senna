"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileWriteErrors.bytesLogFileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesLogFileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesLogFileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesLogFileWriteError
    target = BytesLogFileTarget()
