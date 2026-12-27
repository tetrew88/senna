"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileUnlockedError
    target = LogFileTarget()
