"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFilePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFilePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFilePriorityError
    target = LogFileTarget()
