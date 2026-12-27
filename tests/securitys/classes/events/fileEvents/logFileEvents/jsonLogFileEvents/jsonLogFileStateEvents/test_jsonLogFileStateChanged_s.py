"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileStateChanged
    target = JsonLogFileTarget()
