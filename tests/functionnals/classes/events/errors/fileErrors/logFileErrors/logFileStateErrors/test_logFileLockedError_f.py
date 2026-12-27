"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileLockedError
    target = LogFileTarget()
