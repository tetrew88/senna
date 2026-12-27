"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileActiveError
    target = LogFileTarget()
