"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileLocked
    target = LogFileTarget()
