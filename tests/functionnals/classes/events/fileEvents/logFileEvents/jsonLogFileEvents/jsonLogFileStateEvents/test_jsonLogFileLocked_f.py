"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileLocked
    target = JsonLogFileTarget()
