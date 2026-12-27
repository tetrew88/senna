"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStateErrors.logFileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileReadOnlyError
    target = LogFileTarget()
