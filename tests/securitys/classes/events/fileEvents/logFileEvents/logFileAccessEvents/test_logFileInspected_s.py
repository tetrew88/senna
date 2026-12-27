"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileInspected
    target = LogFileTarget()
