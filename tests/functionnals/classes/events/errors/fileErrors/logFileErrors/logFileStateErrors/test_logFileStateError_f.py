"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileStateError
    target = LogFileTarget()
