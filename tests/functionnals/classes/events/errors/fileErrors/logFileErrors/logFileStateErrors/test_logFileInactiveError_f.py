"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileInactiveError
    target = LogFileTarget()
