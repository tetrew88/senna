"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileStateError
    target = LogFileTarget()
