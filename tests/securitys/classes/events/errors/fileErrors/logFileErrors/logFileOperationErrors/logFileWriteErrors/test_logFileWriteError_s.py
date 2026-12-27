"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileWriteErrors.logFileWriteError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileWriteError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileWriteError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileWriteError
    target = LogFileTarget()
