"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileWriteErrors.bytesLogFileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileWriteError
    target = BytesLogFileTarget()
