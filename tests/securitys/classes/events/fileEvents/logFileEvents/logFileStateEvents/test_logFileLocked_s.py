"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileLocked
    target = LogFileTarget()
