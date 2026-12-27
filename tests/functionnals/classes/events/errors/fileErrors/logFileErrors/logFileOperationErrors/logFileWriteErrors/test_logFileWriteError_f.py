"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileWriteErrors.logFileWriteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileWriteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileWriteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileWriteError
    target = LogFileTarget()
