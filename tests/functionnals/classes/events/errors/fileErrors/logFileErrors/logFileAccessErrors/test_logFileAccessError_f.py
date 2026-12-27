"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileAccessError
    target = LogFileTarget()
