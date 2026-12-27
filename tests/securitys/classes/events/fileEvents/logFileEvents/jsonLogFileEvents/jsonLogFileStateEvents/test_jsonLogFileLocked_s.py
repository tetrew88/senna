"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileLocked
    target = JsonLogFileTarget()
