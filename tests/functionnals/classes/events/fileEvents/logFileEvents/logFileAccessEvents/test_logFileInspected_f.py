"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileInspected
    target = LogFileTarget()
