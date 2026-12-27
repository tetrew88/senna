"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileActiveError
    target = LogFileTarget()
