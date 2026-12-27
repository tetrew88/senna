"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileAccessDenied
    target = LogFileTarget()
