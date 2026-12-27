"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileUnlocked
    target = LogFileTarget()
