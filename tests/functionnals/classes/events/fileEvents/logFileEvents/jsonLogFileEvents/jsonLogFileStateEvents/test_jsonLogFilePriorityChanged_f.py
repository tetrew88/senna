"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFilePriorityChanged
    target = JsonLogFileTarget()
