"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileInspected
    target = JsonLogFileTarget()
