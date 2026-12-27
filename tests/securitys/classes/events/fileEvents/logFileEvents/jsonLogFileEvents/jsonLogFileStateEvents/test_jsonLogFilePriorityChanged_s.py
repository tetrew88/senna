"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFilePriorityChanged
    target = JsonLogFileTarget()
