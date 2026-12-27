"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFilePriorityChanged
    target = LogFileTarget()
