"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileAnalyzed import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileAnalyzed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileAnalyzed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileAnalyzed
    target = JsonLogFileTarget()
