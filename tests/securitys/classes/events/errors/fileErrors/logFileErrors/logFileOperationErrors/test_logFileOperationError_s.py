"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileOperationError
    target = LogFileTarget()
