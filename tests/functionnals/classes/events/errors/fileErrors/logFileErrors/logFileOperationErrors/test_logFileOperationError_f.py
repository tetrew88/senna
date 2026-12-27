"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileOperationError
    target = LogFileTarget()
