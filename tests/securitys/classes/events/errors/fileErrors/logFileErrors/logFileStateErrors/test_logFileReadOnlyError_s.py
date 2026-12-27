"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileReadOnlyError
    target = LogFileTarget()
