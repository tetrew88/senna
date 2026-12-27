"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileUnlocked
    target = LogFileTarget()
