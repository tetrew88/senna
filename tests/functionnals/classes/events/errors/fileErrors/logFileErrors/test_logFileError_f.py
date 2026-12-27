"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileError
    target = LogFileTarget()
