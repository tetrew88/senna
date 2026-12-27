"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileUnlocked
    target = JsonLogFileTarget()
