"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileUnlocked
    target = JsonLogFileTarget()
