"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFilePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFilePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFilePriorityError
    target = LogFileTarget()
