"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFilePriorityChanged
    target = LogFileTarget()
